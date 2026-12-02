from pathlib import Path
import html, base64, re
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from PIL import Image, ImageFont
ROOT=Path(__file__).resolve().parents[1]
W,H=1220,1700
# Palette follows the lab's SketchVLM poster.
NAVY='#0C2340'; INK='#1F2933'; MUTED='#5F6B7A'; WHITE='#FFFFFF'; BLUE='#3E7BE6'; ORANGE='#B8702A'; RED='#C8372D'
HBLUE='#DDE8FB'; HGREEN='#E2F0D9'; HORANGE='#F4B183'; GREY='#C9D1DB'; TRACK='#EEF0F3'; GREEN='#1E9C4B'; ROW='#EEF4FD'
prs=Presentation(); prs.slide_width=Inches(61/2.54); prs.slide_height=Inches(85/2.54)
slide=prs.slides.add_slide(prs.slide_layouts[6]); svg=[]; texts=[]; boxes=[]
S=prs.slide_width/W

def rgb(c): return RGBColor.from_string(c.strip('#'))
def rect(x,y,w,h,fill,stroke=None,r=0,sw=1,kind=None):
    if kind is None: kind=MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE
    if kind==MSO_SHAPE.OVAL:
        svg.append(f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" fill="{fill}"/>')
    else:
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke or "none"}" stroke-width="{sw}"/>')
    s=slide.shapes.add_shape(kind,int(x*S),int(y*S),int(w*S),int(h*S))
    s.shadow.inherit=False
    s.fill.solid(); s.fill.fore_color.rgb=rgb(fill)
    if stroke: s.line.color.rgb=rgb(stroke); s.line.width=int(sw*S)
    else: s.line.fill.background()
    if r and kind==MSO_SHAPE.ROUNDED_RECTANGLE: s.adjustments[0]=min(.5,r/min(w,h))

def font(size,bold): return ImageFont.truetype('Arial Bold.ttf' if bold else 'Arial.ttf',round(size*10))

def text(x,y,t,size=18,c=INK,bold=False,width=500,lh=1.27,link=None,center=False):
    """Editable text; **double asterisks** mark bold spans. Fails if a line overflows."""
    rows=[[(p,bold or i%2==1) for i,p in enumerate(line.split('**')) if p] for line in t.split('\n')]
    texts.append(t.replace('**',''))
    h=len(rows)*size*lh+4
    boxes.append((x,y,width,h,t))
    out=[]
    for n,row in enumerate(rows):
        tw=sum(font(size,b).getlength(p)/10 for p,b in row)
        if tw>width: raise ValueError(f'Text too wide ({tw:.0f}>{width}): {t.split(chr(10))[n]}')
        sx=x+(width-tw)/2 if center else x
        spans=''.join(f'<tspan font-weight="{700 if b else 400}">{html.escape(p)}</tspan>' for p,b in row)
        out.append(f'<text xml:space="preserve" x="{sx:.1f}" y="{y+size*.94+n*size*lh:.1f}" fill="{c}" font-family="Arial" font-size="{size}">{spans}</text>')
    s=''.join(out)
    svg.append(f'<a href="{html.escape(link)}">{s}</a>' if link else s)
    tf=slide.shapes.add_textbox(int(x*S),int(y*S),int(width*S),int(h*S)).text_frame
    tf.word_wrap=False; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    for n,row in enumerate(rows):
        p=tf.paragraphs[0] if n==0 else tf.add_paragraph()
        p.line_spacing=Pt(size*lh*S/12700)
        if center: p.alignment=PP_ALIGN.CENTER
        for part,b in row:
            run=p.add_run(); run.text=part; f=run.font
            f.name='Arial'; f.size=Pt(size*S/12700); f.bold=b; f.color.rgb=rgb(c)
            if link: run.hyperlink.address=link

def picture(name,x,y,width,alt):
    path=ROOT/'assets'/name
    with Image.open(path) as im: height=width*im.height/im.width
    assert x+width<=W and y+height<=H,(name,y+height)
    data=base64.b64encode(path.read_bytes()).decode()
    svg.append(f'<image x="{x}" y="{y}" width="{width}" height="{height}" href="data:image/png;base64,{data}"/>')
    slide.shapes.add_picture(str(path),int(x*S),int(y*S),width=int(width*S)).name=alt
    return y+height

def header(x,y,w,title,fill=HBLUE):
    rect(x,y,w,38,fill); text(x+12,y+5,title,25,NAVY,True,width=w-20)

def badge(x,y,n):
    rect(x,y,28,28,ORANGE,kind=MSO_SHAPE.OVAL); text(x,y+5,str(n),16,WHITE,True,width=28,center=True)

def mark(x,y):
    rect(x,y,19,19,GREEN,r=4); text(x,y+2,'✓',14,WHITE,True,width=19,center=True)

rect(0,0,W,H,WHITE)
# ---- Title block
picture('auburn_tower.png',30,32,138,'Auburn University logo')
text(162,58,'1',17,INK,True,width=16)
picture('uva_logo.png',988,78,188,'University of Virginia logo')
text(1180,70,'2',17,INK,True,width=16)
text(190,24,'PageGuide:',64,NAVY,True,width=790,center=True)
rect(412,96,346,5,RED,r=2); rect(438,105,300,3,RED,r=1)
text(190,118,'Browser Extension to Assist Users in Navigating\na Webpage and Locating Information',28,NAVY,True,width=790,lh=1.18,center=True)
text(120,191,'Tin Nguyen¹, Thang T. Truong¹, Runtao Zhou², Trung Bui, Chirag Agarwal², Anh Totti Nguyen¹',19,INK,width=980,center=True)
text(120,217,'¹Auburn University    ²University of Virginia',16,MUTED,width=980,center=True)
rect(32,246,1156,3,NAVY)

# ---- Left column: motivation and method
header(32,260,452,'Why on-page evidence?')
text(32,308,'- Web agents often answer and act with **no evidence**\n  **on the page**, so people cannot easily check them.\n- **PageGuide** links each claim and action to **visible**\n  **text or visual evidence** you can click to verify.',17,width=452,lh=1.3)
for i,label in enumerate(['Find answers','Guide step by step','Clickable citations','Text evidence','Visual evidence','You stay in control']):
    x=32+(i%2)*232; y=406+(i//2)*28
    mark(x,y); text(x+27,y,label,16.5,INK,True,width=200)
header(32,498,452,'Method')
for i,t in enumerate(['**Index the page:** element IDs and geometry.',
                      '**Route the intent:** Find or Guide.',
                      '**Ground the output** in page text, or in shapes\ndrawn on a screenshot crop.',
                      '**Render the evidence** as highlights and citations.']):
    y=[548,584,620,672][i]
    badge(32,y-4,i+1); text(72,y,t,16.5,width=412)

# ---- Right column: Figure 1
bottom=picture('paper_fig1.png',500,262,688,'Paper Figure 1')
text(500,bottom+7,'**(a)** Current agents answer without on-page evidence. **(b)** PageGuide anchors each claim\nto the page: click a citation, jump to the evidence, and verify it.',15,MUTED,width=688)

# ---- Examples
header(32,712,1156,'PageGuide Examples',HORANGE)
bottom=picture('find_example_cropped.png',32,762,1156,'Find example')
text(32,bottom+6,'**Find.** Every entity in the answer carries a citation to the highlighted words on the Wikipedia page.',15,MUTED,width=1156)
bottom=picture('paper_fig2.png',50,1036,672,'Paper Figure 2: Guide example')
text(32,bottom+4,'**Guide.** Waits for confirmation, navigates, and keeps evidence for each step of the trajectory.',15,MUTED,width=712)
header(768,1042,420,'Try it in your terminal',HORANGE)
rect(768,1092,420,40,'#1E2433',r=6)
text(782,1104,'npx skills add tinxai/pageguide_terminal -g',15,'#E7ECF2',True,width=398)
text(768,1146,'**PageGuide Terminal** (/pg) brings the same idea to\ncoding agents: Claude Code, Codex, OpenCode, Pi.',16,width=420)
text(768,1196,'Scan to read and try PageGuide',18,NAVY,True,width=420,center=True)
for i,(qr,label,link) in enumerate([('qr_paper.png','Paper','https://arxiv.org/abs/2604.23772'),
                                    ('qr_project.png','Project','https://pageguide.github.io/'),
                                    ('qr_terminal.png','Terminal demo','https://pageguide.github.io/pageguide/')]):
    x=768+i*147
    picture(qr,x,1222,126,label+' QR code')
    text(x,1346,label,14,NAVY,True,width=126,link=link,center=True)

# ---- User study (left) and results (right)
header(32,1370,452,'User study: can people verify?')
text(32,1418,'**92 participants**, within-subject, **8 tasks** each.\nHighlights and references **on vs. off**.\nFind / Guide × text / visual evidence; correct and\nincorrect answers counterbalanced.',16.5,width=452,lh=1.34)
text(32,1514,'**Measures:** verification accuracy, time, interaction\neffort, and user perceptions.',16.5,width=452)
text(32,1564,'Student sample in a controlled lab. Time savings vary\nby task and answer correctness.',14.5,MUTED,width=452)

header(500,1370,688,'Results at a glance',HGREEN)
text(500,1416,'Human verification accuracy: grounding off vs. on',17,NAVY,True,width=560)
rect(500,1440,688,2,NAVY)
bx,bw=738,340
for i,(name,off,on) in enumerate([('Overall',65,77),('Find',53,62),('Guide',76,88)]):
    y=1449+i*46
    if i==0: rect(500,y-3,688,44,ROW)
    text(508,y+10,name,17,NAVY,True,width=90)
    for j,(label,v,col) in enumerate([('Off',off,GREY),('On',on,BLUE)]):
        yy=y+j*20
        text(612,yy+2,'Evidence '+label.lower(),14,INK,j==1,width=118)
        rect(bx,yy+3,bw,13,TRACK); rect(bx,yy+3,bw*v/100,13,col)
        text(bx+bw+8,yy+2,f'{v}%',14.5,INK,j==1,width=44)
    rect(1140-6,y+6,54,28,GREEN,r=4); text(1134,y+12,f'+{on-off}',15.5,WHITE,True,width=54,center=True)
rect(500,1587,688,2,NAVY)
text(500,1595,'**Mean verification time fell from 73 s to 67 s.** Gains in percentage points; overall p < .01.',14.5,width=688)

# ---- Footer
rect(32,1620,1156,3,NAVY)
rect(32,1634,330,52,TRACK,r=6)
text(46,1640,'NeurIPS 2026 · Atlanta',19,NAVY,True,width=310)
text(46,1665,'Evaluation of Interactive Agents Workshop',13.5,INK,width=310)
text(392,1642,'**Take-away:** evaluate whether people can **verify** an agent.',16,NAVY,width=470)
text(392,1667,'Contact: ttn0011@auburn.edu',14,MUTED,width=420)
text(888,1642,'arXiv:2604.23772',15,NAVY,True,width=300,link='https://arxiv.org/abs/2604.23772')
text(888,1667,'pageguide.github.io',14,MUTED,width=300,link='https://pageguide.github.io/')
for x,y,w,h,t in boxes: assert x>=0 and y>=0 and x+w<=W+8 and y+h<=H,(x,y,w,h,t)
(ROOT/'pageguide-poster.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="610mm" height="850mm" viewBox="0 0 {W} {H}">'+''.join(svg)+'</svg>')
prs.save(ROOT/'pageguide-poster.pptx')
(ROOT/'source/poster-text.txt').write_text('\n\n'.join(texts))
print('Built',len(slide.shapes),'shapes')
