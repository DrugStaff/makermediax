import json, cv2, os
res=json.load(open('tagstrokes.json'))
out=[]
for r in res:
    d='M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in r['p'])
    cls=' class="dr"' if r['drip'] else ''
    out.append(f'<path d="{d}" stroke-width="{r["w"]}"{cls}/>')
paths=''.join(out)
open('gen_paths.svg','w').write(paths)
im=cv2.imread('/mnt/user-data/uploads/1c1e144c-image.jpg'); cv2.imwrite('/home/claude/makermediax/public/img/romko-prague.webp',im,[cv2.IMWRITE_WEBP_QUALITY,88])
cl=cv2.imread('clean2.png'); cv2.imwrite('/home/claude/makermediax/public/img/romko-prague-clean.webp',cl,[cv2.IMWRITE_WEBP_QUALITY,84])
print(len(paths)//1024,'KB paths',[os.path.getsize('/home/claude/makermediax/public/img/'+f)//1024 for f in ('romko-prague.webp','romko-prague-clean.webp')])
