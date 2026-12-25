"""Original conceptual vector illustrations for the twelve demo articles."""
from pathlib import Path
from html import escape
import math

OUT = Path(__file__).parent.parent/'web_site/dj_python/static/editorial/art'
OUT.mkdir(parents=True, exist_ok=True)
red='#dd262f'; dark='#2a1119'; cream='#fff3df'; pink='#f6b5a8'; orange='#e9864a'; grey='#b1a5a0'; burgundy='#6d142b'
def rect(x,y,w,h,c,rx=0,**kw):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" ' + ' '.join(f'{k.replace("_","-")}="{v}"' for k,v in kw.items())+'/>'
def circle(x,y,r,c,**kw):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" ' + ' '.join(f'{k.replace("_","-")}="{v}"' for k,v in kw.items())+'/>'
def line(x,y,x2,y2,c=cream,w=2):
    return f'<path d="M{x} {y}L{x2} {y2}" stroke="{c}" stroke-width="{w}" fill="none"/>'
def path(d,c='none',s='none',w=1):
    return f'<path d="{d}" fill="{c}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def text(x,y,t,c=cream,size=22):
    return f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial,sans-serif" font-weight="bold" font-size="{size}" letter-spacing="3">{escape(t)}</text>'
def box(x,y,w,h,c):
    return rect(x,y,w,h,c,6)+rect(x+15,y+14,w-30,4,dark,2,opacity=".25")
def iso(x,y,wide,height,deep,c1,c2,c3):
    return path(f'M{x} {y}l{wide} {-deep} {wide} {deep} {-wide} {deep}Z',c1)+path(f'M{x} {y}v{height}l{wide} {deep}v{-height}Z',c2)+path(f'M{x+wide} {y+deep}l{wide} {-deep}v{height}l{-wide} {deep}Z',c3)
def build(i,bg,label,body):
    grid=''.join(line(x,0,x,600,cream,.7) for x in range(0,960,60))+''.join(line(0,y,960,y,cream,.7) for y in range(0,600,60))
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="600" viewBox="0 0 960 600"><defs><pattern id="dots" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="#fff" opacity=".28"/></pattern><filter id="shadow"><feDropShadow dx="0" dy="18" stdDeviation="17" flood-color="#160b12" flood-opacity=".26"/></filter></defs>{rect(0,0,960,600,bg)}<g opacity=".16">{grid}</g><rect x="0" y="0" width="960" height="600" fill="url(#dots)" opacity=".55"/><g filter="url(#shadow)">{body}</g>{rect(0,530,960,70,dark)}{text(38,573,f'EDITORIAL / {i:02d}  ·  {label}',cream,17)}{text(873,573,'↗',pink,24)}{rect(38,35,54,5,red)}{text(38,63,'ESTUDO VISUAL',cream if bg not in (cream,pink) else dark,13)}</svg>'''
    (OUT/f'{i:02d}.svg').write_text(svg,encoding='utf-8')

build(1,burgundy,'ARQUITETURA',iso(180,345,180,96,88,pink,'#ac2034',red)+iso(360,260,180,96,88,cream,'#d8bfa7','#b59b90')+iso(535,173,134,98,65,orange,red,burgundy)+line(100,470,860,470,pink,2))
build(2,cream,'TESTES',rect(170,110,590,370,dark,13)+rect(194,138,542,314,burgundy,8)+''.join(rect(228,170+i*87,468,65,cream,8)+circle(267,202+i*87,19,red)+path(f'M258 {202+i*87}l6 6 12 -14','none',cream,4)+rect(310,191+i*87,258-i*40,8,burgundy,4)+rect(310,209+i*87,183,5,grey,3) for i in range(3)))
build(3,dark,'PROTÓTIPO',rect(110,175,300,290,pink,10)+rect(130,195,260,42,burgundy,6)+rect(130,253,112,90,cream,6)+rect(258,253,132,90,red,6)+rect(130,360,260,75,cream,6)+line(410,320,514,320,pink,5)+path('M498 303L519 320L498 337','none',pink,5)+rect(538,87,270,415,cream,22)+rect(558,116,230,65,red,7)+rect(558,200,230,130,pink,7)+rect(558,352,105,105,burgundy,7)+rect(679,352,109,105,orange,7))
build(4,burgundy,'CONTRATOS',rect(98,160,300,250,cream,10)+rect(562,160,300,250,cream,10)+text(126,203,'CLIENTE',dark,22)+text(590,203,'API',dark,22)+''.join(rect(128,236+i*45,240-(i%2)*40,11,burgundy,5)+rect(590,236+i*45,230-(i%2)*50,11,red,5) for i in range(3))+path('M398 250H540L520 232M540 250L520 268','none',cream,6)+path('M562 325H420L440 307M420 325L440 343','none',pink,6)+circle(480,285,35,red)+text(460,294,'{}',cream,23))
build(5,dark,'OBSERVABILIDADE',rect(92,100,776,372,burgundy,12)+rect(118,127,724,68,red,9)+text(148,169,'SINAIS / SISTEMA',cream,22)+rect(118,221,468,225,cream,9)+path('M140 407L191 380L236 389L289 315L334 342L390 274L440 300L496 265L560 302','none',red,8)+rect(607,221,235,103,pink,9)+rect(607,343,235,103,cream,9)+''.join(rect(632+i*42,428-(i*11+20),24,i*11+20,burgundy,3) for i in range(5))+circle(725,272,35,burgundy)+path('M710 272L722 282L741 254','none',cream,5))
build(6,pink,'ENTREGAS', ''.join(iso(110+i*160,394-i*63,95,58,46,cream if i%2 else orange,burgundy,red) for i in range(5))+path('M109 470Q420 252 800 101','none',dark,7)+path('M765 104L804 99L795 140','none',dark,7))
build(7,burgundy,'INTEGRAÇÃO', ''.join(line(480,296,x,y,pink,6) for x,y in [(240,150),(725,150),(240,442),(725,442)])+''.join(circle(x,y,91,cream)+circle(x,y,68,red)+path(f'M{x-26} {y}l18 17 35 -43','none',cream,9) for x,y in [(240,150),(725,150),(240,442),(725,442)])+circle(480,296,96,dark)+circle(480,296,67,cream)+text(446,306,'+</>',burgundy,26))
build(8,dark,'MIGRAÇÃO', ''.join(rect(100,126+i*106,280,78,cream,8)+circle(135,165+i*106,10,red)+rect(164,152+i*106,183,10,burgundy,4) for i in range(3))+path('M380 165H455Q485 165 485 210V270M380 271H480M380 377H455Q485 377 485 330V270M480 270H584','none',pink,6)+path('M560 247L584 270L560 293','none',pink,6)+rect(589,138,276,270,red,12)+''.join(rect(610,161+i*70,233,55,cream,5)+circle(643,188+i*70,10,burgundy) for i in range(3)))
build(9,cream,'DESCOBERTA',circle(420,285,176,burgundy)+circle(420,285,146,pink)+circle(420,285,110,cream)+path('M536 403L706 490','none',burgundy,38)+circle(420,285,79,red)+text(393,319,'?',cream,102)+''.join(rect(x,y,106,8,burgundy,4) for x,y in [(660,135),(690,166),(650,197),(105,420),(86,451)]))
build(10,burgundy,'ACESSIBILIDADE',rect(104,98,752,370,cream,11)+rect(129,125,702,52,dark,6)+text(153,157,'INTERFACE ACESSÍVEL',cream,18)+rect(129,204,330,226,pink,8)+text(148,329,'Aa',burgundy,100)+rect(488,204,341,95,burgundy,8)+text(509,261,'CONTRASTE',cream,20)+rect(488,321,341,109,red,8)+rect(503,336,311,80,'none',7,stroke=cream,stroke_width=4)+text(527,384,'FOCO VISÍVEL',cream,22))
build(11,pink,'DECISÕES',rect(246,115,397,365,burgundy,9)+rect(287,75,397,365,cream,9)+text(327,135,'REGISTRO / ADR',burgundy,22)+''.join(text(327,178+i*73,l,burgundy,14)+rect(327,192+i*73,288,10,grey,4)+rect(327,209+i*73,224,6,pink,3) for i,l in enumerate(['CONTEXTO','ALTERNATIVAS','DECISÃO']))+circle(650,390,64,red)+path('M621 389l20 19 37 -43','none',cream,8))
build(12,dark,'INDICADORES',rect(100,105,760,360,cream,10)+''.join(line(140,173+i*59,820,173+i*59,grey,2) for i in range(5))+''.join(rect(155+i*105,427-h,62,h,red if i==5 else burgundy,4) for i,h in enumerate([70,130,106,175,145,236]))+path('M187 342L292 285L397 309L502 240L607 270L712 168','none',orange,7)+''.join(circle(x,y,7,orange) for x,y in [(187,342),(292,285),(397,309),(502,240),(607,270),(712,168)])+text(149,148,'DADOS ILUSTRATIVOS',dark,16))
