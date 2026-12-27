import os,base64
from xml.sax.saxutils import escape as e
for d in ("hero","thumbnails","sections","ui"): os.makedirs("assets/"+d,exist_ok=True)
BG,PANEL,CREAM,OR,MUTE="#07100c","#0d1813","#f4ead5","#ff7a2f","#9aa89f"
C="'Bebas Neue','Oswald','Arial Narrow','Roboto Condensed',Impact,sans-serif"
S="-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
def T(x,y,t,s=18,f=CREAM,fam=S,x_=""): return f'<text x="{x}" y="{y}" font-size="{s}" fill="{f}" font-family="{fam}" {x_}>{e(t)}</text>'
def R(x,y,w,h,f,r=0,x_=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {x_}/>'
def grad(i,a,b): return f'<linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
def save(p,w,h,body,label): open("assets/"+p,"w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{e(label)}">{body}</svg>')

# portrait: hero/anime-character.png replaces the vector placeholder
png="assets/hero/anime-character.png"
if os.path.exists(png):
    art=f'<image href="data:image/png;base64,{base64.b64encode(open(png,"rb").read()).decode()}" x="560" y="0" width="640" height="480" preserveAspectRatio="xMidYMin slice"/>'
else:
    art='''<circle cx="930" cy="200" r="190" fill="url(#glow)"/>
<path d="M730 480Q750 370 865 345L935 380L1005 345Q1120 370 1145 480Z" fill="#090b0c"/>
<path d="M900 300h70v60l-35 30l-35-30Z" fill="#d99a7c"/>
<path d="M850 170Q850 90 935 90T1020 175Q1018 285 935 335Q852 285 850 170Z" fill="#efb896"/>
<path d="M825 285Q850 250 840 180Q825 75 915 62Q960 30 1000 75Q1060 90 1040 180Q1035 260 1060 290L1005 270L1015 180Q985 170 975 130Q955 180 900 190L925 145Q890 185 850 195L870 275Z" fill="#111015"/>
<g fill="none" stroke="#24191a" stroke-width="5"><circle cx="893" cy="220" r="33"/><circle cx="977" cy="220" r="33"/><path d="M926 215q9-8 18 0M878 221q15-9 30 0M962 221q15-9 30 0M915 290q20 9 40 0"/></g>'''
hero=f'''<defs><clipPath id="c"><rect width="1200" height="480" rx="24"/></clipPath>{grad("bg","#0b1a13","#5a2432")}
<radialGradient id="glow"><stop stop-color="#ffb45c"/><stop offset="1" stop-color="#ff5d73" stop-opacity="0"/></radialGradient>
<linearGradient id="fade"><stop offset=".4" stop-color="{BG}"/><stop offset=".75" stop-color="{BG}" stop-opacity="0"/></linearGradient></defs>
<g clip-path="url(#c)">{R(0,0,1200,480,"url(#bg)")}{art}{R(0,0,1200,480,"url(#fade)")}
{T(56,80,"▶ NOW STREAMING",20,OR,x_='font-weight="700" letter-spacing="4"')}
{T(52,205,"KANISHK PATIL",118,CREAM,C,'font-weight="700" textLength="620" lengthAdjust="spacingAndGlyphs"')}
{R(56,232,90,4,OR)}
{T(56,280,"SEASON 01  |  Computer Science Student",22)}
{T(56,314,"Full Stack Developer  |  AI/ML Explorer",22)}
{T(56,390,"“Building things that make technology feel like magic.”",22,MUTE,x_='font-style="italic"')}</g>'''
save("hero/hero-banner.svg",1200,480,hero,"Now streaming: Kanishk Patil")
for n,t,f,c,w in (("view","▶  VIEW PROFILE",CREAM,BG,220),("about","ⓘ  MORE ABOUT ME","#26342c",CREAM,240)):
    save(f"ui/{n}.svg",w,56,R(0,0,w,56,f,10)+T(w/2,35,t,18,c,x_='text-anchor="middle" font-weight="700"'),t)

def header(n,t,sub):
    save(f"ui/{n}.svg",1200,72,R(0,0,1200,72,BG,14)+T(24,50,t,40,CREAM,C,'font-weight="700"')+T(1176,46,sub,20,MUTE,x_='text-anchor="end"')+R(24,66,1152,2,OR),t)
header("continue","CONTINUE BUILDING","most recently updated")
header("top","TOP ON GITHUB","ranked by stars")

art_shapes=['<ellipse cx="150" cy="65" rx="85" ry="42"/><circle cx="150" cy="65" r="24"/>',
 '<circle cx="150" cy="65" r="52"/><ellipse cx="150" cy="65" rx="22" ry="52"/><path d="M98 65h104M106 40h88M106 90h88"/>',
 '<path d="M150 14l46 26v52l-46 26l-46-26V40ZM104 40l46 26l46-26M150 66v52"/>',
 '<path d="M80 30h105v70H80ZM105 18h115v70M130 8h110v68"/>']
P=[("chitra","chitra-saathi","CHITRA SAATHI","#ff5f8f","#7a1f5c","AI visual accessibility","OCR, AI vision, multilingual audio","OCR + AI vision"),
("climate","climateverse","CLIMATEVERSE","#31d6d0","#163d91","Digital twin of India’s climate","Three.js, React, WebGL, climate data","Three.js"),
("geek","geekstober","GEEKSTOBER FEST","#ffb13b","#a3241f","Open-source contributions","React, Node.js, Express, MongoDB","React"),
("port","portfolio","PORTFOLIO","#4f8dff","#b0306a","Cinematic 3D portfolio","Next.js, Three.js, interactive","Next.js")]
for i,(k,fn,name,a,b,d,tech,main) in enumerate(P):
    def thumb(extra): return f'<defs>{grad("g",a,b)}</defs>'+R(0,0,300,280,PANEL,16)+R(10,10,280,150,"url(#g)",10)+f'<g fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="3" transform="translate(0 15)">{art_shapes[i]}</g>'+extra
    title=lambda y: T(16,y,name,30,CREAM,C,'font-weight="700"')
    save(f"thumbnails/{fn}.svg",300,280,thumb(title(195)+T(16,220,f"S1:E{i+1}",14,OR,x_='font-weight="700"')+T(16,244,d,16)+T(16,266,tech,13,MUTE)),name)
    save(f"thumbnails/{fn}-rank.svg",300,280,thumb(T(280,75,f"{i+1:02}",68,"none",C,'text-anchor="end" font-weight="700" stroke="#fff" stroke-width="2"')+title(200)+T(16,230,main,15,OR)+T(16,258,d,16)),f"Rank {i+1}: {name}")

def rows(n,t,items):
    b=R(0,0,1200,190,PANEL,16)+T(24,50,t,34,CREAM,C,'font-weight="700"')+R(24,64,70,3,OR)
    for i,(h,v) in enumerate(items):
        y=105+i*32; b+=T(24,y,h,19,OR)+T(300,y,v,19)
    save(f"sections/{n}.svg",1200,190,b,t+": "+"; ".join(v for _,v in items))
rows("tech-stack","THE TECH STACK",[("Web","React, Next.js, Node.js, Express"),("Data and 3D","MongoDB, Three.js, WebGL"),("AI","OCR, AI vision")])
rows("currently-exploring","THE NEXT EPISODE",[("Exploring","AI/ML applications"),("Goal","Combine engineering and design")])

G="https://github.com/KANISHK-PATIL"
links=[G+"/Chitra-Saathi",G+"?tab=repositories&q=climate",G+"?tab=repositories&q=geek",G+"/PORTFOLIO"]
def img(src,alt,w): return f'<img src="assets/{src}" alt="{alt}" width="{w}">'
def row(suf): return '<p align="center">\n'+"\n".join(f'<a href="{l}">{img(f"thumbnails/{p[1]}{suf}.svg",p[2],"24%")}</a>' for p,l in zip(P,links))+'\n</p>\n'
def one(src,alt): return f'<p align="center">{img(src,alt,"100%")}</p>\n'
open("README.md","w").write(one("hero/hero-banner.svg","Kanishk Patil: CS student, full stack developer, AI/ML explorer")+
f'<p align="center">\n<a href="{G}">{img("ui/view.svg","View profile",180)}</a>\n<a href="{G}/PORTFOLIO">{img("ui/about.svg","More about me",196)}</a>\n</p>\n\n'+
one("ui/continue.svg","Continue building")+row("")+one("ui/top.svg","Top on GitHub")+row("-rank")+
one("sections/tech-stack.svg","Tech stack: React, Next.js, Node.js, Express, MongoDB, Three.js, WebGL, OCR, AI vision")+
one("sections/currently-exploring.svg","Exploring AI/ML; combining engineering and design"))
