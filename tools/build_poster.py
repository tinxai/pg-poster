from pathlib import Path
import math, html, base64
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR
from PIL import Image, ImageFont
ROOT=Path(__file__).resolve().parents[1]
W,H=1220,1700
INK='#152F37'; TEAL='#007F78'; ORANGE='#C45820'; MUTED='#52666B'; PALE='#EAF4F1'; LINE='#CCDAD7'; BG='#FAFCFA'; GREY='#AAB9BD'
prs=Presentation(); prs.slide_width=Inches(61/2.54); prs.slide_height=Inches(85/2.54)
slide=prs.slides.add_slide(prs.slide_layouts[6]); svg=[]; texts=[]; bounds=[]
S=prs.slide_width/W

def color(c): return RGBColor.from_string(c.strip('#'))
def rect(x,y,w,h,fill=BG,stroke=None,r=0,sw=1):
 svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke or "none"}" stroke-width="{sw}"/>')
 shape=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE,int(x*S),int(y*S),int(w*S),int(h*S))
 shape.fill.solid(); shape.fill.fore_color.rgb=color(fill)
 if stroke: shape.line.color.rgb=color(stroke); shape.line.width=Pt(sw*S/12700)
 else: shape.line.fill.background()
 if r:
  try: shape.adjustments[0]=min(.15,r/min(w,h))
  except: pass
 return shape

def line(x1,y1,x2,y2,c=LINE,sw=2):
 svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}"/>')
 shape=slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,int(x1*S),int(y1*S),int(x2*S),int(y2*S)); shape.line.color.rgb=color(c); shape.line.width=Pt(sw*S/12700)

def arrow(x1,y1,x2,y2,c=TEAL,sw=3):
 line(x1,y1,x2,y2,c,sw)
 a=math.atan2(y2-y1,x2-x1)
 for off in [-.55,.55]:line(x2,y2,x2-12*math.cos(a+off),y2-12*math.sin(a+off),c,sw)

def text(x,y,t,size=20,c=INK,bold=False,width=1100,lh=1.23,link=None):
 # top-aligned boxes; SVG baselines follow Arial font metrics.
 lines=t.split('\n'); texts.append(t)
 font=ImageFont.truetype('Arial Bold.ttf' if bold else 'Arial.ttf',round(size*10))
 for s in lines:
  tw=font.getlength(s)/10
  if tw>width+2: raise ValueError(f'Text too wide ({tw:.1f}>{width}): {s}')
 h=len(lines)*size*lh+5
 bounds.append((x,y,width,h,t))
 svgt=f'<text x="{x}" y="{y+size*.94}" fill="{c}" font-family="Arial" font-size="{size}" font-weight="{700 if bold else 400}">'
 for i,s in enumerate(lines):svgt+=f'<tspan x="{x}" dy="{size*lh if i else 0}">{html.escape(s)}</tspan>'
 svgt+='</text>'
 svg.append(f'<a href="{html.escape(link)}">{svgt}</a>' if link else svgt)
 box=slide.shapes.add_textbox(int(x*S),int(y*S),int(width*S),int(h*S));tf=box.text_frame
 tf.clear();tf.word_wrap=False;tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
 for i,s in enumerate(lines):
  p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.text=s;p.font.name='Arial';p.font.size=Pt(size*S/12700);p.font.bold=bold;p.font.color.rgb=color(c)
  p.line_spacing=Pt(size*lh*S/12700);p.space_before=Pt(0);p.space_after=Pt(0)
  if link:
   for run in p.runs:run.hyperlink.address=link
 return box

def heading(x,y,n,title,width=540):
 rect(x,y+1,32,32,TEAL,r=6);text(x+8,y+3,str(n),21,'#FFFFFF',True,width=25)
 text(x+46,y,title,28,INK,True,width=width-46)

def logo(name,x,y,width):
 path=ROOT/'assets'/f'{name}_logo.png'
 with Image.open(path) as im:
  height=width*im.height/im.width
 assert x+width<=W and y+height<=H
 data=base64.b64encode(path.read_bytes()).decode('ascii')
 svg.append(f'<image x="{x}" y="{y}" width="{width}" height="{height}" href="data:image/png;base64,{data}"/>')
 pic=slide.shapes.add_picture(str(path),int(x*S),int(y*S),width=int(width*S))
 pic.name=f'{name.upper()} university logo'

rect(0,0,W,H,BG)
def picture(name,x,y,width,alt):
 path=ROOT/'assets'/name
 with Image.open(path) as im: height=width*im.height/im.width
 assert x+width<=W and y+height<=H
 mime='image/png'
 svg.append(f'<image x="{x}" y="{y}" width="{width}" height="{height}" href="data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"/>')
 pic=slide.shapes.add_picture(str(path),int(x*S),int(y*S),width=int(width*S)); pic.name=alt
 print(name,'bottom y =',round(y+height))
rect(0,0,W,12,TEAL)
text(48,35,'EVALUATION OF INTERACTIVE AGENTS  /  NeurIPS 2026',17,TEAL,True)
text(48,70,'PageGuide',78,INK,True)
logo('auburn',652,87,220)
logo('uva',924,86,248)
text(48,161,'Browser extension to assist users in navigating a webpage',27,INK,True)
text(48,196,'and locating information',27,INK,True)
text(48,244,'Tin Nguyen¹  ·  Thang T. Truong¹  ·  Runtao Zhou²  ·  Trung Bui',19,INK)
text(48,272,'Chirag Agarwal²  ·  Anh Totti Nguyen¹',19,INK)
text(48,302,'¹ Auburn University     ² University of Virginia',17,MUTED)
# Main takeaway banner
rect(48,340,1124,120,INK,r=12)
text(70,357,'Make AI answers verifiable on the page.',36,'#FFFFFF',True,width=1080)
text(70,410,'Clickable citations connect claims and actions to visible text or visual evidence.',22,'#E1EFEC',width=1080)
# Demonstration area: Figure 1 from the paper PDF + PageGuide Terminal demo (redrawn as live text)
heading(48,490,1,'See the evidence where you browse',1124)
rect(48,536,704,472,'#FFFFFF',LINE,12)
picture('paper_fig1.png',62,556,676,'Paper Figure 1')
text(62,954,'Paper Fig. 1. A: agents answer with no on-page evidence. B: PageGuide anchors',16,MUTED,width=676)
text(62,976,'each claim to the page; click a citation, the page scrolls to the span, you verify.',16,MUTED,width=676)
# Terminal card (content copied from pageguide.github.io/pageguide, Find demo)
TB='#0E131A'
rect(772,536,400,318,TB,'#2A3441',12)
for i,c in enumerate(['#FF5F57','#FEBC2E','#28C840']): rect(790+i*20,552,12,12,c,r=6)
text(868,550,'PageGuide Terminal  /pg',16,'#8491A1',True,width=290,link='https://pageguide.github.io/pageguide/')
text(790,584,'$ /pg find Nevado Mismi on the\n   Amazon River Wikipedia page',17,'#F7821E',True,width=366)
text(790,640,'Nevado Mismi is the Amazon’s most\ndistant source: a peak in the\nPeruvian Andes. [1]',18,'#E7ECF2',True,width=366)
rect(790,716,364,120,'#FFFFFF',r=6)
text(806,726,'Amazon River',17,INK,True,width=200)
text(806,752,'A study found the most distant source',16,INK,width=336)
text(806,774,'to be the',16,INK,width=80)
rect(884,770,126,26,'#FFDA4A','#F7821E',4,2);text(890,774,'Nevado Mismi',16,INK,True,width=116)
text(1016,774,'drainage',16,INK,width=100)
text(806,802,'in the Peruvian Andes …',16,INK,width=336)

text(790,858,'The cited words are highlighted on the page itself.',15,MUTED,width=380)
# Install card
rect(772,886,400,122,PALE,LINE,12)
text(790,900,'TRY IT: PAGEGUIDE TERMINAL SKILL',15,TEAL,True,width=366)
rect(790,922,364,34,TB,r=6)
text(802,930,'npx skills add tinxai/pageguide_terminal -g',14,'#E7ECF2',True,width=344)
text(790,966,'Works with Claude Code, Codex, OpenCode, Pi.',16,INK,width=366)
text(790,984,'Evidence stays on your machine.',16,MUTED,width=366)
# Method
heading(48,1018,2,'How it works',1124)
steps=[('Index the page','DOM IDs + geometry'),('Route intent','Find or Guide'),('Ground the output','Text or screenshot region'),('Render evidence','Highlights + citations')]
for i,(a,b) in enumerate(steps):
 x=48+i*286
 rect(x,1066,266,82,PALE,r=8)
 text(x+14,1078,a,20,INK,True,width=244)
 text(x+14,1110,b,17,MUTED,width=244)
 if i<3:arrow(x+268,1106,x+284,1106,TEAL,2)
# study left, results right
heading(48,1181,3,'Evaluate human verification',556)
text(48,1232,'92 participants · within-subject study',22,INK,True,width=548)
text(48,1270,'Eight tasks per participant, comparing evidence\nhighlights and references on vs. off.',20,INK,width=548)
text(48,1337,'Find / Guide  ×  text / visual evidence\nCorrect and incorrect answers counterbalanced.',20,INK,width=548)
text(48,1404,'Measures: verification accuracy, time,\ninteraction effort, and user perceptions.',20,INK,width=548)
text(48,1474,'Scope: student sample in a controlled lab.\nHighlights do not persist across page visits;\ntime savings vary by task and answer correctness.',17,MUTED,width=548)
# Results full separate visual card
rect(620,1181,552,355,'#FFFFFF',LINE,12)
text(640,1200,'Grounding improves verification',25,INK,True,width=514)
text(640,1241,'ACCURACY',15,MUTED,True,width=244)
text(914,1241,'MEAN TIME',15,MUTED,True,width=230)
text(640,1266,'65% → 77%',34,TEAL,True,width=266)
text(914,1266,'73s → 67s',32,TEAL,True,width=240)
text(640,1311,'+12 percentage points',18,MUTED,width=260)
text(914,1311,'6 seconds faster',18,MUTED,width=235)
line(640,1352,1152,1352)
text(640,1367,'Verification accuracy by mode',18,INK,True,width=500)
text(640,1401,'Find',18,INK,True,width=100)
text(751,1401,'53% → 62%',22,TEAL,True,width=220)
text(1015,1404,'+9 pp',17,MUTED,width=130)
text(640,1440,'Guide',18,INK,True,width=100)
text(751,1440,'76% → 88%',22,TEAL,True,width=220)
text(1015,1443,'+12 pp',17,MUTED,width=130)
text(640,1494,'Overall effects: p < .01; mixed-effects models.',16,MUTED,width=515)
# Footer
line(48,1570,1172,1570,TEAL,2)
text(48,1590,'Evaluate whether people can verify an agent.',28,INK,True,width=1000)
text(48,1630,'Paper + code: pageguide.github.io',21,TEAL,True,width=850,link='https://pageguide.github.io/')
text(48,1662,'arXiv:2604.23772v5  ·  Contact: ttn0011@auburn.edu',16,MUTED,width=950,link='https://arxiv.org/abs/2604.23772')
qr=ROOT/'assets/project-qr.png'
if qr.exists():
 svg.append(f'<image x="1063" y="1584" width="106" height="106" href="data:image/png;base64,{base64.b64encode(qr.read_bytes()).decode()}"/>')
 slide.shapes.add_picture(str(qr),int(1063*S),int(1584*S),width=int(106*S),height=int(106*S))
for x,y,w,h,t in bounds:
 assert x>=0 and y>=0 and x+w<=W+1 and y+h<=H+1,(x,y,w,h,t)
(ROOT/'pageguide-poster.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="610mm" height="850mm" viewBox="0 0 {W} {H}">'+''.join(svg)+'</svg>')
prs.save(ROOT/'pageguide-poster.pptx')
(ROOT/'source/poster-text.txt').write_text('\n\n'.join(texts))
print('Built SVG and editable PPTX.',len(slide.shapes),'native shapes. Word count:',len(' '.join(texts).split()))
