import math, json, base64, io
from PIL import Image
X=(10,10,12,255); K=(23,23,27,255)
def stub(ang):
    # toco 4x6 na grade 2x, pivô no meio da base; borda X à esquerda nas 4 linhas de cima
    out={}
    a=math.radians(ang); ca,sa=math.cos(a),math.sin(a)
    px,py=2.0,6.0
    for gy in range(-4,8):
        for gx in range(-5,10):
            cx,cy=gx+0.5-px,gy+0.5-py
            # rotação inversa
            ux= ca*cx+sa*cy+px; uy=-sa*cx+ca*cy+py
            if 0<=ux<4 and 0<=uy<6:
                ix,iy=int(ux),int(uy)
                out[(gx,gy)]= X if (ix<=1 and iy<=3) else K
    return out
def frame2x(base1x, ang, ox=6, oy=24):
    im=base1x.convert('RGBA').resize((64,64),Image.NEAREST)
    for (gx,gy),c in stub(ang).items():
        x,y=ox+gx,oy+gy
        if 0<=x<64 and 0<=y<64 and (gy<6 or im.getpixel((x,y))[3]==0): im.putpixel((x,y),c)
    return im
WAG=[-15,-30,-15,0,15,30,15,0]
def abanar():
    b=Image.open('sprites/madrugada/rabinho/rig/abanar_semrabo/abanar_semrabo_0.png')
    fr=[(frame2x(b,0),400)]
    for _ in range(3):
        for a in WAG: fr.append((frame2x(b,a),40))
    fr.append((frame2x(b,0),600)); return fr
def olhar():
    m=json.load(open('sprites/madrugada/rabinho/rig/virar_A6p_semrabo/manifest.json'))['frames']
    ims=[Image.open('sprites/madrugada/rabinho/rig/virar_A6p_semrabo/'+f['file']) for f in m]
    # quadros 0-2 ida, 3..11 parada olhando (com abanar), depois volta
    fr=[(frame2x(ims[i],0),m[i]['duration']) for i in range(3)]
    hold=ims[3]
    fr.append((frame2x(hold,0),150))
    for _ in range(2):
        for a in WAG: fr.append((frame2x(hold,a),40))
    fr.append((frame2x(hold,0),160))
    for i in range(12,len(ims)): fr.append((frame2x(ims[i],0),m[i]['duration']))
    return fr
if __name__=='__main__':
    fr=abanar(); k=6
    pick=[fr[0][0],fr[2][0],fr[6][0]]
    sh=Image.new('RGBA',(3*(64*k//2+6),64*k//2),(243,243,243,255))
    for i,im in enumerate(pick):
        bb=Image.new('RGBA',(64,64),(243,243,243,255)); bb.alpha_composite(im)
        sh.paste(bb.resize((64*3,64*3),Image.NEAREST),(i*(64*3+6),0))
    sh.crop((0,40,sh.width,130)).save('rabo2x.png')
    print(len(fr), len(olhar()))

def abanar_var(seq, dur, reps):
    b=Image.open('sprites/madrugada/rabinho/rig/abanar_semrabo/abanar_semrabo_0.png')
    fr=[(frame2x(b,0),400)]
    for _ in range(reps):
        for a in seq: fr.append((frame2x(b,a),dur))
    fr.append((frame2x(b,0),600)); return fr
VARS=[('Rápido, com meio','lado, meio, outro lado, meio; 50 ms cada, 3 vezes',[-30,0,30,0],50,3),
      ('Seco','vai direto de um lado pro outro, sem quadro do meio; 60 ms, 4 vezes',[-30,30],60,4),
      ('Curtinho e rápido','balanço menor e mais rápido, sem meio; 40 ms, 5 vezes',[-20,20],40,5),
      ('Animado','balanço maior e bem rápido, sem meio; 35 ms, 6 vezes',[-35,35],35,6)]

POS={'cima':0,'diagonal':-45,'reto':-90,'encolhido':-140}
def frame_pos(b, ang):
    im=b.convert('RGBA').resize((64,64),Image.NEAREST)
    for (gx,gy),c in stub(ang).items():
        x,y=6+gx,24+gy
        if 0<=x<64 and 0<=y<64: im.putpixel((x,y),c)
    return im
def _base(): return Image.open('sprites/madrugada/rabinho/rig/abanar_semrabo/abanar_semrabo_0.png')
def ir(a0,a1,step=15,dur=45):
    out=[]; n=max(1,int(abs(a1-a0)//step))
    for i in range(1,n+1): out.append((a0+(a1-a0)*i/n,dur))
    return out
def posicoes():
    b=_base(); seq=[(0,500)]
    cur=0
    for p in ('diagonal','reto','encolhido'):
        seq+=ir(cur,POS[p]); seq.append((POS[p],600)); cur=POS[p]
    seq+=ir(cur,0); seq.append((0,400))
    return [(frame_pos(b,a),d) for a,d in seq]
def abanar_em(pos, ritmo, amp=30, dur=60):
    b=_base(); c=POS[pos]
    if pos=='encolhido': amp=12
    if ritmo=='continuo':
        seq=[(c-amp,dur),(c+amp,dur)]
    else:
        seq=[(c,700)]+[(c-amp,dur),(c+amp,dur)]*3+[(c,500)]+[(c-amp,dur),(c+amp,dur)]*2+[(c,900)]
    return [(frame_pos(b,a),d) for a,d in seq]
if __name__=='__main__':
    b=_base(); k=3
    angs=[0,-45,-90,-160]
    sh=Image.new('RGBA',(4*(64*k+6),64*k),(243,243,243,255))
    for i,a in enumerate(angs):
        bb=Image.new('RGBA',(64,64),(243,243,243,255)); bb.alpha_composite(frame_pos(b,a))
        sh.paste(bb.resize((64*k,64*k),Image.NEAREST),(i*(64*k+6),0))
    sh.crop((0,40,sh.width,140)).save('posicoes.png')
