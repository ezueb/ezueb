import sys
from PIL import Image, ImageDraw
from design import run
import numpy as np
S=float(sys.argv[1]); out=sys.argv[2]
Z=16; Wpx,Hpx=int(1280*S),int(400*S)
BG=(10,15,26); COOL=(159,211,255); WARM=(255,213,145)
text=Image.open("text.png").convert("RGBA").resize((Wpx,Hpx),Image.LANCZOS)
states=run()[:160]; N=len(states)
def mix(c,a): return tuple(round(BG[i]+(c[i]-BG[i])*a) for i in range(3))
frames=[]
for g in range(N):
    a=states[g]; p=states[(g-1)%N]; p2=states[(g-2)%N]
    im=Image.new("RGB",(Wpx,Hpx),BG); d=ImageDraw.Draw(im)
    for j in range(25):
        for i in range(80):
            on=a[j,i]; was=p[j,i] and not on; was2=p2[j,i] and not on and not p[j,i]
            if not (on or was or was2): continue
            behind=(i*Z<900 and j*Z>150); f=.3 if behind else (.5+.5*(i*Z/1280))
            col=mix(COOL,.62*f) if on else mix(WARM,(.3 if was else .13)*f)
            x0,y0=(i*Z+2)*S,(j*Z+2)*S
            d.rectangle([x0,y0,x0+(Z-4)*S-1,y0+(Z-4)*S-1],fill=col)
    im=im.convert("RGBA"); im.alpha_composite(text); frames.append(im.convert("RGB"))
sheet=Image.new("RGB",(Wpx,Hpx*8))
for k in range(8): sheet.paste(frames[k*N//8],(0,Hpx*k))
pal=sheet.quantize(colors=128,method=Image.Quantize.MEDIANCUT)
q=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
q[0].save(out,save_all=True,append_images=q[1:],duration=140,loop=0,optimize=True,disposal=1)
frames[40].save(out.replace(".gif","_still.png"))
