# banners/qring.svg + banners/qpill.svg: drawn (vector) in the style of the owner's quiz pictures of 28-11-2026 – clean edges, nothing cropped from a bitmap
# usage (site root): python3 tools/design_refs/make_quiz_svg.py
import math
G='<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff1a8"/><stop offset=".35" stop-color="#f0c030"/><stop offset=".7" stop-color="#c88a10"/><stop offset="1" stop-color="#f6d56a"/></linearGradient>'
def pol(cx,cy,r,a):return cx+r*math.cos(a),cy+r*math.sin(a)
def sector(r1,r2,a0,a1):
    x1,y1=pol(50,50,r2,a0);x2,y2=pol(50,50,r2,a1);x3,y3=pol(50,50,r1,a1);x4,y4=pol(50,50,r1,a0)
    return f'M{x1:.2f} {y1:.2f}A{r2} {r2} 0 0 1 {x2:.2f} {y2:.2f}L{x3:.2f} {y3:.2f}A{r1} {r1} 0 0 0 {x4:.2f} {y4:.2f}Z'
cols=[('#1f9a58','#0d6b3a'),('#c02a3c','#7d1020'),('#2a8fcb','#125c8c'),('#13907c','#0a5f52'),('#f2a52a','#c4720a'),('#c02a3c','#7d1020'),('#2a8fcb','#125c8c'),('#1f9a58','#0d6b3a')]
defs='';segs='';div=''
for i,(c1,c2) in enumerate(cols):
    a0=math.radians(i*45-90+2.2);a1=math.radians((i+1)*45-90-2.2)
    defs+=f'<radialGradient id="s{i}" cx="50" cy="50" r="46" gradientUnits="userSpaceOnUse"><stop offset=".62" stop-color="{c2}"/><stop offset="1" stop-color="{c1}"/></radialGradient>'
    segs+=f'<path d="{sector(31.5,43,a0,a1)}" fill="url(#s{i})"/>'
    ab=math.radians(i*45-90);x1,y1=pol(50,50,31.5,ab);x2,y2=pol(50,50,43,ab)
    div+=f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#f0c030" stroke-width="2.6"/>'
ring=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100"><defs>{G}{defs}<radialGradient id="c" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#fffdf4"/><stop offset="1" stop-color="#f1e4c0"/></radialGradient></defs>
<circle cx="50" cy="50" r="49" fill="url(#g)"/><circle cx="50" cy="50" r="49" fill="none" stroke="#9a6400" stroke-width=".8"/>
<circle cx="50" cy="50" r="43.6" fill="#8a5a00"/>{segs}{div}
<circle cx="50" cy="50" r="31.2" fill="url(#g)"/><circle cx="50" cy="50" r="31.2" fill="none" stroke="#9a6400" stroke-width=".6"/>
<circle cx="50" cy="50" r="28.2" fill="url(#c)"/><circle cx="50" cy="50" r="28.2" fill="none" stroke="#b8860b" stroke-width=".7"/></svg>'''
open('banners/qring.svg','w').write(ring)
# ---- pill: 300x60, ends 40 wide (finials), middle stretches
def fin(x,s):   # finial on the left (s=1) or right (s=-1): two nested diamonds
    X=lambda v:x+s*v
    d1=f'M{X(0)} 30L{X(17)} 11L{X(34)} 30L{X(17)} 49Z'
    d2=f'M{X(7)} 30L{X(17)} 19L{X(27)} 30L{X(17)} 41Z'
    return f'<path d="{d1}" fill="url(#g)" stroke="#9a6400" stroke-width="1"/><path d="{d2}" fill="#0f5a36" stroke="#9a6400" stroke-width="1"/>'
pill=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 60" width="300" height="60"><defs>{G}<linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f7a45"/><stop offset=".55" stop-color="#0a6236"/><stop offset="1" stop-color="#084d2b"/></linearGradient></defs>
{fin(0.5,1)}{fin(299.5,-1)}
<rect x="28" y="3.5" width="244" height="53" rx="17" fill="url(#g)"/><rect x="28" y="3.5" width="244" height="53" rx="17" fill="none" stroke="#8a5a00" stroke-width=".9"/>
<rect x="32" y="7.5" width="236" height="45" rx="13.5" fill="url(#p)"/><rect x="32" y="7.5" width="236" height="45" rx="13.5" fill="none" stroke="#f6d56a" stroke-width="1.1"/>
<rect x="37" y="12" width="226" height="36" rx="10" fill="none" stroke="#3fae7a" stroke-opacity=".35" stroke-width=".8"/></svg>'''
open('banners/qpill.svg','w').write(pill)
