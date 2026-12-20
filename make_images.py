#!/usr/bin/env python3
"""LinkedIn panels — ELE 261 PatchCore. Real sample grids cropped from project samples/."""
from PIL import Image, ImageDraw, ImageFont
import os
OUT = os.path.expanduser('~/workspace/linkedin_projects_20261217/04_ele261_patchcore')
A = f'{OUT}/assets'
W,H = 2400,1800
BG=(8,14,24); PANEL=(16,28,44); PANEL2=(20,36,56)
CYAN=(0,212,255); ORANGE=(255,122,26); GREEN=(46,230,150)
WHITE=(245,249,255); MUTED=(168,186,205); LINE=(52,84,112)
def font(sz,bold=True):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',sz)
def canvas():
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im,'RGBA')
    for x in range(0,W,120): d.line([(x,0),(x,H)],fill=(255,255,255,10))
    for y in range(0,H,120): d.line([(0,y),(W,y)],fill=(255,255,255,10))
    d.rectangle([0,0,W,14],fill=CYAN); d.rectangle([0,14,W,20],fill=ORANGE)
    return im,d
def txt(d,xy,s,sz,color=WHITE,bold=True,anchor='la'):
    d.text(xy,s,font=font(sz,bold),fill=color,anchor=anchor)
def wrap(d,xy,s,sz,maxw,color=MUTED,lh=1.28,bold=False):
    words,lines,cur=s.split(),[],''
    for w_ in words:
        t=(cur+' '+w_).strip()
        if d.textlength(t,font=font(sz,bold))<=maxw: cur=t
        else: lines.append(cur); cur=w_
    if cur: lines.append(cur)
    y=xy[1]
    for ln in lines:
        d.text((xy[0],y),ln,font=font(sz,bold),fill=color); y+=sz*lh
    return y
def panel(d,box,fill=PANEL,outline=LINE,rad=28,width=3):
    d.rounded_rectangle(box,radius=rad,fill=fill,outline=outline,width=width)
def paste_cover(im,src,box,rad=24):
    x0,y0,x1,y1=box; tw,th=x1-x0,y1-y0
    s=src.copy(); scale=max(tw/s.width,th/s.height)
    s=s.resize((int(s.width*scale)+1,int(s.height*scale)+1),Image.LANCZOS)
    cx,cy=(s.width-tw)//2,(s.height-th)//2
    s=s.crop((cx,cy,cx+tw,cy+th))
    mask=Image.new('L',(tw,th),0)
    ImageDraw.Draw(mask).rounded_rectangle([0,0,tw,th],radius=rad,fill=255)
    im.paste(s,(x0,y0),mask)
def grid_panel(name,i):
    # samples are 1024x286: header ~30px, then 4 panels of 256
    im=Image.open(f'{A}/{name}').convert('RGB')
    return im.crop((i*256,30,(i+1)*256,286))
def header(d,kicker,title,sub=None):
    txt(d,(110,84),kicker,40,CYAN)
    txt(d,(110,140),title,86,WHITE)
    if sub: wrap(d,(112,248),sub,42,2150,MUTED)
def footer(d,s='ELE 261  •  Image Processing  •  New Ismailia National University'):
    txt(d,(110,H-92),s,36,MUTED,False)
def stat(d,box,big,label,color=CYAN):
    panel(d,box,fill=PANEL2)
    txt(d,((box[0]+box[2])//2,box[1]+34),big,76,color,anchor='ma')
    wrap(d,(box[0]+36,box[1]+132),label,34,box[2]-box[0]-72,MUTED)
def chip(d,xy,s,color=CYAN,sz=36):
    w=d.textlength(s,font=font(sz))+56
    d.rounded_rectangle([xy[0],xy[1],xy[0]+w,xy[1]+sz+34],radius=34,outline=color,width=3,fill=(10,24,40))
    txt(d,(xy[0]+28,xy[1]+16),s,sz,WHITE)
    return xy[0]+w+24

# ---------- 01 COVER ----------
im,d=canvas()
txt(d,(110,80),'ELE 261  •  IMAGE PROCESSING  •  INDUSTRIAL AI',40,CYAN)
txt(d,(108,138),'DEFECT DETECTION',118,WHITE)
txt(d,(108,262),'WITH PATCHCORE',118,CYAN)
wrap(d,(112,408),'Learning only what “healthy” looks like — then flagging every patch that does not belong. A 42-category, six-benchmark industrial anomaly-detection pipeline.',44,2180,MUTED)
# sample strips: pcb anomaly Original|Enhanced|GT ; kolektor defective Original|Enhanced|GT
rows=[('visa_pcb1_anomaly.png','VisA PCB — anomalous board'),
      ('kolektor_defective.png','KolektorSDD2 — defective surface')]
y=560
for name,label in rows:
    txt(d,(110,y),label,38,ORANGE); y+=58
    labels=['Original','Enhanced 256','Ground truth']
    for i,pi in enumerate([0,2,3]):
        x=110+i*740
        src=grid_panel(name,pi)
        if pi==3:
            d.rounded_rectangle([x,y,x+700,y+330],radius=24,fill=(0,0,0))
            s2=src.copy(); s2.thumbnail((700,330),Image.LANCZOS)
            im.paste(s2,(x+(700-s2.width)//2,y+(330-s2.height)//2))
        else:
            paste_cover(im,src,(x,y,x+700,y+330))
        d.rounded_rectangle([x,y,x+700,y+330],radius=24,outline=LINE,width=3)
        txt(d,(x+22,y+274),labels[i],34,WHITE)
    y+=372
stats=[('27,049','real images counted file by file'),('42','categories, 6 benchmarks'),
       ('19,138','defect-free training images'),('1%','coreset of healthy patch memory')]
for i,(b,l) in enumerate(stats):
    x=110+i*560
    stat(d,(x,1400,x+520,1620),b,l,[CYAN,GREEN,ORANGE,CYAN][i])
footer(d)
im.save(f'{OUT}/01_cover.png')

# ---------- 02 PIPELINE ----------
im,d=canvas()
header(d,'THE PIPELINE','From six benchmarks to one verdict',
       'One manifest, one leakage-free protocol, two preprocessing arms, one memory bank — measured the same way for every category.')
steps=[
 ('1  SOURCES','MVTec AD · VisA · KolektorSDD2\nBTAD · MPDD · MVTec LOCO AD\nOfficial routes, integrity-checked',CYAN),
 ('2  UNIFIED MANIFEST','27,049 rows — one per image\nfilename · split · defect type\nlabel · mask · source · category',GREEN),
 ('3  SPLITS (seed 42)','Train 19,138 defect-free only\nValidation 4,078 — thresholds\nFinal Test 3,833 — evaluated once',ORANGE),
 ('4  PREPROCESSING','Baseline: resize 256, ImageNet\nEnhanced: CLAHE + Gaussian\nat native size, before resizing',CYAN),
 ('5  PATCHCORE','WideResNet50-2 layer2+layer3\n3×3 patch aggregation\nGreedy coreset keeps 1%',GREEN),
 ('6  OUTPUT + METRICS','Defect score + anomaly map\nImage AUROC · Pixel AUROC\nAUPRO @ FPR 0.30, per category',ORANGE),
]
for i,(t,body,c) in enumerate(steps):
    x=110+(i%3)*740; y=430+(i//3)*520
    panel(d,(x,y,x+700,y+460))
    d.rounded_rectangle([x,y,x+700,y+86],radius=28,fill=PANEL2)
    txt(d,(x+36,y+20),t,42,c)
    yy=y+122
    for ln in body.split('\n'):
        txt(d,(x+36,yy),ln,38,WHITE,False); yy+=58
    if i%3<2:
        txt(d,(x+712,y+196),'›',72,CYAN)
    if i==2:
        txt(d,(x+330,y+466),'⌄',64,CYAN)
panel(d,(110,1490,2290,1650),fill=PANEL2,outline=ORANGE)
wrap(d,(150,1522),'Design rule: no defective image is ever shown during training or memory-bank fitting. Thresholds are chosen on Validation only — the Final Test is touched exactly once.',40,2060,WHITE)
footer(d)
im.save(f'{OUT}/02_pipeline.png')

# ---------- 03 DATASET ----------
im,d=canvas()
header(d,'THE EVIDENCE BASE','27,049 images. Counted, not quoted.',
       'Every figure below was counted file by file from our local copy — not copied from a paper headline.')
rows=[
 ('MVTec AD','15','5,354','1,258','CC BY-NC-SA 4.0'),
 ('VisA (Amazon Science)','12','10,821','1,200','CC BY 4.0'),
 ('KolektorSDD2','1','3,337','3,335','CC BY-NC-SA 4.0'),
 ('BTAD','3','2,540','290','not stated by authors'),
 ('MPDD','6','1,346','282','CC BY-NC-SA 4.0'),
 ('MVTec LOCO AD','5','3,651','1,246','CC BY-NC-SA 4.0'),
]
cols=[110,820,1080,1420,1760]; heads=['Benchmark','Categories','Images','Mask files','Licence']
y=440
panel(d,(110,y,2290,y+92),fill=PANEL2,outline=CYAN)
for x,h in zip(cols,heads): txt(d,(x+30,y+24),h,40,CYAN)
y+=112
for r in rows:
    panel(d,(110,y,2290,y+104))
    for j,(x,v) in enumerate(zip(cols,r)):
        txt(d,(x+30,y+28),v,42,WHITE if j==0 else MUTED,j==0)
    y+=124
panel(d,(110,y,2290,y+118),fill=PANEL2,outline=GREEN)
for x,v in zip(cols,['Landed suite','42','27,049','7,611','']):
    txt(d,(x+30,y+32),v,46,GREEN)
y+=158
stats=[('4,379','anomalous images with pixel ground truth'),
       ('27,048','processed at native size · 52 archives + manifest'),
       ('1.0000','Image AUROC — measured, metal_nut Baseline')]
for i,(b,l) in enumerate(stats):
    x=110+i*740
    stat(d,(x,y,x+700,y+220),b,l,[ORANGE,CYAN,GREEN][i])
footer(d)
im.save(f'{OUT}/03_dataset.png')

# ---------- 04 METHOD ----------
im,d=canvas()
header(d,'THE METHOD','A memory bank of healthy patches',
       'PatchCore never sees a defect in training. Anything far from healthy memory is the alarm.')
# left: method steps
panel(d,(110,440,1180,1080))
txt(d,(150,478),'HOW IT SCORES',42,CYAN)
items=[
 ('Features','WideResNet50-2, layer2 + layer3 mid-level features.'),
 ('Patches','3×3 local aggregation, stride 1.'),
 ('Memory','Greedy coreset keeps 1% of healthy patches (ε = 0.90).'),
 ('Score','Nearest-neighbour distance (k = 1), re-weighted ×9.'),
 ('Map','Gaussian smoothing σ=4 → map.'),
]
yy=556
for t,b in items:
    txt(d,(150,yy),t,40,ORANGE)
    yy=wrap(d,(430,yy+2),b,37,690,MUTED)+30
# right: sample enhanced + GT
txt(d,(1260,440),'REAL SAMPLE — VisA candle',38,ORANGE)
paste_cover(im,grid_panel('visa_candle_anomaly.png',2),(1260,496,2290,820))
d.rounded_rectangle([1260,496,2290,820],radius=24,outline=LINE,width=3)
txt(d,(1284,764),'Enhanced 256',34,WHITE)
paste_cover(im,grid_panel('visa_candle_anomaly.png',3),(1260,848,2290,1080))
d.rounded_rectangle([1260,848,2290,1080],radius=24,outline=LINE,width=3)
txt(d,(1284,1024),'Ground-truth mask',34,WHITE)
# bottom: bug + honesty
panel(d,(110,1130,1180,1650),fill=PANEL2,outline=ORANGE)
txt(d,(150,1168),'THE BUG WE CAUGHT FIRST',42,ORANGE)
wrap(d,(150,1240),'The test loader read only test/defective — but MVTec stores each defect type in its own folder. Evaluation would have loaded ZERO defective images. Fixed to walk every per-defect folder; verified on bottle: train 209 · test-good 20 · defective 63 · all 63 masks matched.',39,950,WHITE)
panel(d,(1260,1130,2290,1650),fill=PANEL2,outline=GREEN)
txt(d,(1300,1168),'MEASURED RESULTS — metal_nut',42,GREEN)
wrap(d,(1300,1240),'Full run: 220 healthy train → 172,480 patches → 1,725 coreset. Test: 115 images (22 good / 93 defective). Baseline: Image AUROC 1.0000 · Pixel 0.9846 · PRO 0.9108. Enhanced: 0.9985 · 0.9822 · 0.8977 — enhancement did not help here. Measured, not assumed.',39,950,WHITE)
footer(d)
im.save(f'{OUT}/04_method.png')
print('done')
