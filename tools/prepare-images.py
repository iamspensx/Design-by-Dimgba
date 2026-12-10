import sys,os,re,json
from PIL import Image,ImageStat
Image.MAX_IMAGE_PIXELS=None
src,out=sys.argv[1],sys.argv[2];os.makedirs(out+'/work',exist_ok=True);res=[]
for f in sorted(os.listdir(src)):
    im=Image.open(os.path.join(src,f));im.load()
    slug=re.sub(r'[^a-z0-9]+','-',os.path.splitext(f)[0].lower()).strip('-')
    if im.mode in('RGBA','LA','P'):
        im=im.convert('RGBA');a=im.split()[3]
        rgb=im.convert('RGB');lum=ImageStat.Stat(rgb.convert('L'),mask=a.point(lambda v:255 if v>128 else 0)).mean[0]
        bg=(20,20,20) if lum>160 else (245,245,245)
        base=Image.new('RGB',im.size,bg);base.paste(im,mask=a);im=base;tr=True
    else: im=im.convert('RGB');tr=False
    for suf,m in(('',2000),('-t',900)):
        c=im.copy();c.thumbnail((m,m),Image.LANCZOS);c.save(f'{out}/work/{slug}{suf}.jpg',quality=82,optimize=True,progressive=True)
    res.append(dict(f=f,slug=slug,w=im.width,h=im.height,flat=tr))
print(json.dumps(res,indent=0))
