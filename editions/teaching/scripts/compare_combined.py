#!/usr/bin/env python3
"""Render and compare every combined lecture body with its approved isolated PDF.

Only the bottom 4% footer band is excluded from pixel comparison, since the
course page numerator/denominator changes. Inspect combined footers/boundaries
separately. Requires Poppler and Pillow/pypdf in the bundled runtime.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
from PIL import Image, ImageChops, ImageEnhance
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parent.parent

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dpi',type=int,default=100)
    args=parser.parse_args()
    dest=ROOT/'build/visual/course-compare'
    dest.mkdir(parents=True,exist_ok=True)
    jobs=[('combined',ROOT/'build/advanced-algebra-teaching.pdf')]
    jobs += [(f'lecture-{n:02d}',ROOT/f'build/lecture-{n:02d}.pdf') for n in range(1,21)]
    def render(job):
        name,pdf=job; folder=dest/name; folder.mkdir(parents=True,exist_ok=True)
        count=len(PdfReader(pdf).pages)
        metadata={'pdf':str(pdf.relative_to(ROOT)),'sha256':sha(pdf),'pages':count,'dpi':args.dpi}
        record=folder/'render.json'
        images=sorted(folder.glob('page-*.png'))
        if record.is_file() and json.loads(record.read_text())==metadata and len(images)==count:
            return name,images,metadata
        for file in images:
            file.unlink()
        subprocess.run(['pdftoppm','-r',str(args.dpi),'-png',str(pdf),str(folder/'page')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
        images=sorted(folder.glob('page-*.png'))
        if len(images)!=count:
            raise RuntimeError(f'{name}: rendered {len(images)} pages, expected {count}')
        record.write_text(json.dumps(metadata,indent=2)+'\n')
        return name,images,metadata
    with ThreadPoolExecutor(max_workers=4) as pool:
        results={name:(images,metadata) for name,images,metadata in pool.map(render,jobs)}
    combined,combined_meta=results['combined']
    rows=[]; mismatches=[]; cursor=1
    def compare(left,right,lecture,isolated_page,combined_page):
        with Image.open(left) as original,Image.open(right) as joined:
            a,b=original.convert('RGB'),joined.convert('RGB')
            row=dict(lecture=lecture,isolated_page=isolated_page,combined_page=combined_page,
                     isolated_image=str(left.relative_to(ROOT)),combined_image=str(right.relative_to(ROOT)))
            if a.size!=b.size:
                row.update(equal=False,issue='different page dimensions',sizes=[a.size,b.size])
            else:
                crop=(0,0,a.width,round(a.height*0.96))
                ac,bc=a.crop(crop),b.crop(crop)
                diff=ImageChops.difference(ac,bc)
                box=diff.getbbox()
                row.update(equal=box is None,compared_box=crop,difference_box=box)
                if box is not None:
                    panel=Image.new('RGB',(a.width*3,a.height),(225,225,225))
                    panel.paste(a,(0,0));panel.paste(b,(a.width,0))
                    panel.paste(ImageEnhance.Contrast(diff).enhance(4),(a.width*2,0))
                    path=dest/f'difference-{lecture}-{isolated_page:02d}.png'
                    panel.save(path);row['difference_image']=str(path.relative_to(ROOT))
            rows.append(row)
            if not row['equal']:
                mismatches.append(row)
    compare(results['lecture-01'][0][0],combined[0],'cover',1,1)
    boundaries=[]
    for n in range(1,21):
        ident=f'{n:02d}';isolated,metadata=results[f'lecture-{ident}']
        start=cursor+1
        for index in range(1,len(isolated)):
            if cursor>=len(combined):
                raise RuntimeError('combined PDF ends before approved lecture content')
            compare(isolated[index],combined[cursor],ident,index+1,cursor+1)
            cursor+=1
        boundaries.append(dict(lecture=ident,divider_page=start,first_content_page=start+1,last_page=cursor))
    if cursor!=len(combined):
        raise RuntimeError(f'combined has {len(combined)-cursor} extra pages')
    report=dict(status='identical-bodies' if not mismatches else 'differences-need-inspection',
        dpi=args.dpi,combined=combined_meta,compared_pages=len(rows),
        footer_excluded_fraction=0.04,mismatch_count=len(mismatches),boundaries=boundaries,
        note='Pixel equality supplements the independent all-page mathematical/visual reviews; footers and lecture boundaries require separate inspection.',
        mismatches=mismatches,pages=rows)
    (dest/'comparison.json').write_text(json.dumps(report,indent=2)+'\n')
    # A compact boundary sheet includes the first and last page of each lecture.
    selected=[(1,'Course cover')]
    for boundary in boundaries:
        ident=boundary['lecture']
        selected += [(boundary['divider_page'],f'L{ident} divider'),
                     (boundary['first_content_page'],f'L{ident} first'),
                     (boundary['last_page'],f'L{ident} last')]
    for start in range(0,len(selected),6):
        batch=selected[start:start+6]
        with Image.open(combined[0]) as sample:
            width,height=sample.size
        sheet=Image.new('RGB',(width*2+36,(height+28)*3+18),(225,225,225))
        from PIL import ImageDraw
        draw=ImageDraw.Draw(sheet)
        for offset,(page,label) in enumerate(batch):
            x=12+(offset%2)*(width+12);y=12+(offset//2)*(height+28)
            draw.text((x,y),f'{label} / PDF {page}',fill='black')
            with Image.open(combined[page-1]) as picture:
                sheet.paste(picture.convert('RGB'),(x,y+18))
        sheet.save(dest/f'boundaries-{start//6+1:02d}.png')
    print(f'{report["status"]}: {len(rows)} pages compared, {len(mismatches)} body differences; combined SHA-256 {combined_meta["sha256"]}')

if __name__=='__main__':
    main()
