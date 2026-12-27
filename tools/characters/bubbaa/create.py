from pathlib import Path
import sys,json,shutil,numpy as np
sys.path.insert(0,str(Path.cwd()))
from rbx import outfit as O
from PIL import Image,ImageDraw
from math import *
out=Path('assets/avatars_classic/bubbaa');out.mkdir(exist_ok=True)
src=out.parent/'remy'
a=json.loads((src/'avatar.json').read_text());a['name']='bubbaa';a['parts']['Head']['color']=O.rgb('e6b693').tolist()
h=a['accessories'][0]
h['verts']=(np.array(h['verts'])*[.96,.73,.84]+[0,.035,0]).round(5).tolist()
for v in h["verts"]:
 if v[1]>.39:
  k=max(.58,1-(v[1]-.39)*2.4)
  v[0]*=k;v[2]*=k
im=np.asarray(Image.open(src/h['texture']).convert('RGB'),float)
Image.fromarray(np.clip(im*[1.1,.84,.72]+[42,26,17],0,255).astype('uint8')).save(out/h['texture'])
def paint(part,x,y,z,nz,ny,S):
 f=nz<-.5
 c=np.tile(O.rgb('fafafa'),(len(x),1))
 if 'leg' in part:
  c[:]=O.rgb('bfa989')
  c+= (.021*np.sin(18*x+6*y)+.012*np.sin(38*y+8*x)+.008*np.cos(53*x))[:,None]
  u=np.where(abs(nz)>.5,x*(-1 if part=='left_leg' else 1)-.26,z)
  c[abs(x)>.45]*=.88
  m=(abs(u)<.206)&(abs(y-.06)<.42)
  c[m]*=.95;c[m&((abs(u)>.181)|(abs(y-.06)>.392)|(abs(y-.27)<.023))]*=.78
  c[m&(y>.30)]*=1.13
  c[abs(y+.74)<.025]*=.74;c[y<-.79]=O.rgb('f7f7f5');c[abs(y+.932)<.014]=.68
 elif part=='torso':
  u=abs(x)
  c[y<-.85]=.105
  c[abs(y+.59)<.014]=.85
  m=f&(abs(x+.56)<.218)&(abs(y-.175)<.288)
  c[m&((abs(x+.56)>.203)|(abs(y-.175)>.275)|(abs(y-.35)<.012))]=.82
  c[f&(y>.63)&(abs(u-(.145+.78*(y-.63)))<.014)]=.58
  c[f&(y>.63)&(abs(u-(.145-.39*(y-.63)))<.011)]=.58
  c[f&(((y>.641)&(u<.113-.61*abs(y-.795)))|((y<.70)&(u<.092-.041*y)&(y>-.98+u)))]=.12
 else:
  c[abs(y+.665)<.012]=.65;c[abs(y+.82)<.018]=.86;c[y<-.84]=O.rgb('e6b693')
 return c
O._top=O._bottom=paint
O.paint_atlas({}).save(out/'body.png')
face=Image.new('RGBA',(256,256));d=ImageDraw.Draw(face)
for i in [-1,1]:
 def poly(pts,col):d.polygon([(128+i*x,y) for x,y in pts],col)
 poly([(15,101),(90,111),(78,135),(33,133)],'#241a1a')
 poly([(19,106),(83,113),(74,130),(30,130)],'#fffafa')
 poly([(17,103),(64,107),(58,131),(28,132)],'#130f14')
 poly([(10,108),(25,98),(93,109),(82,115),(25,108)],'#0c090b')
 poly([(12,93),(27,83),(73,91),(29,89)],'#392524')
d.line([(119,183),(125,180),(139,181)],fill='#291f1b',width=4)
face.save(out/'face.png');face.save('assets/generated/faces/bubbaa.png')
def surface(name,center,rings,color,ribs=0):
 v=[];fs=[];ns=[];N=192 if ribs else 40
 for j,(y,rx,rz) in enumerate(rings):
  lo=rings[max(0,j-1)];hi=rings[min(len(rings)-1,j+1)]
  for i in range(N):
   t=tau*i/N;w=1+ribs*cos(48*t)
   v.append([center[0]+rx*w*sin(t),center[1]+y,center[2]-rz*w*cos(t)])
   n=np.array([sin(t)*(hi[0]-lo[0]),lo[1]-hi[1],-cos(t)*(hi[0]-lo[0])]);ns.append((n/np.linalg.norm(n)).round(4).tolist())
   if j:
    k=j*N+i;l=j*N+(i+1)%N;fs.extend([[k-N,k,l],[k-N,l,l-N]])
 a['accessories'].append(dict(name=name,id=700+len(a['accessories']),part='Head',texture=None,tint=O.rgb(color).tolist(),verts=np.round(v,5).tolist(),faces=fs,normals=ns,uvs=[[0,0]]*len(v)))
surface('Knit cap',(0,0,.085),[(.33,.94,.83),(.48,.99,.87),(.67,.95,.84),(.83,.884,.79),(.99,.77,.71),(1.12,.61,.57),(1.22,.39,.35),(1.27,.001,.001)],'f4f4f3',.004)
surface('Ribbed fold',(0,0,.085),[(.49,.91,.8),(.51,1,.89),(.59,1.015,.904),(.78,.956,.859),(.81,.937,.836),(.812,.89,.79)],'eeeeed',.012)
for sign in [-1,1]:
 surface('Ear flap',(.856*sign,0,.095),[(-.52,.01,.02),(-.48,.11,.21),(-.32,.145,.36),(.22,.16,.47),(.56,.126,.4),(.68,.001,.001)],'e9e9e9',.013)
surface('Label',(0,.65,-.82),[(-.118,.202,.024),(.118,.202,.024)],'ffffff')
(out/'avatar.json').write_text(json.dumps(a))
spec=json.loads(Path('avatars_classic/remy.json').read_text());spec.update(name='bubbaa',role='classmate in a white knit hat and black tie',face='assets/generated/faces/bubbaa.png',shirt=None,pants=None)
spec['body_colors']=dict.fromkeys(spec['body_colors'],'#E6B693')
Path('avatars_classic/bubbaa.json').write_text(json.dumps(spec,indent=2))

