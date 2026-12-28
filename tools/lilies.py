"""Draws every lily on the site as SVG. Run: python3 tools/lilies.py"""
import math, random, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "site/assets"
PAL = {  # edge, body, heart, rib, freckle
 "pink":  ("#fff0f6","#ff8fbd","#e8317f","#b80f5a","#8f0c47"),
 "blush": ("#ffffff","#ffd0e2","#ff94bf","#e2588f","#c43a75"),
 "white": ("#ffffff","#fffafc","#ffe3ee","#e9b3c8","#e58fb0"),
}
def defs(k):
    e,b,h,r,f = PAL[k]
    return f'''<linearGradient id="{k}w"><stop offset="0" stop-color="{e}"/><stop offset=".2" stop-color="{b}"/><stop offset=".5" stop-color="{h}"/><stop offset=".8" stop-color="{b}"/><stop offset="1" stop-color="{e}"/></linearGradient>
<linearGradient id="{k}l" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#d9e8a0" stop-opacity=".95"/><stop offset=".2" stop-color="#d9e8a0" stop-opacity="0"/><stop offset=".72" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".65"/></linearGradient>'''
def petal(k, ang, w, L, rnd, back=False):
    e,b,h,r,f = PAL[k]
    t = rnd.uniform(-9,9); j = lambda: rnd.uniform(-2.5,2.5)
    d = (f"M0 0C{-w*.3:.1f} {-L*.12:.1f} {-w+j():.1f} {-L*.3:.1f} {-w+j():.1f} {-L*.52:.1f}"
         f"C{-w*.95+j():.1f} {-L*.74:.1f} {-w*.32+t*.4:.1f} {-L*.9:.1f} {t:.1f} {-L:.1f}"
         f"C{w*.36+t*.4:.1f} {-L*.88:.1f} {w*.98+j():.1f} {-L*.72:.1f} {w+j():.1f} {-L*.5:.1f}"
         f"C{w+j():.1f} {-L*.28:.1f} {w*.3:.1f} {-L*.12:.1f} 0 0Z")
    s = f'<g transform="rotate({ang:.1f})"><path d="{d}" fill="url(#{k}w)" stroke="{r}" stroke-opacity=".28" stroke-width=".8"/><path d="{d}" fill="url(#{k}l)"/>'
    if back: s += f'<path d="{d}" fill="{r}" opacity=".13"/>'
    s += f'<path d="M0 -6Q{t*.1:.1f} {-L*.5:.1f} {t*.85:.1f} {-L*.93:.1f}" fill="none" stroke="{r}" stroke-opacity=".5" stroke-width="1.5" stroke-linecap="round"/>'
    for q in (-.5,.5):
        s += f'<path d="M{q*4:.1f} -12Q{q*w*1.25:.1f} {-L*.5:.1f} {t*.7+q*w*.3:.1f} {-L*.84:.1f}" fill="none" stroke="{r}" stroke-opacity=".17" stroke-width=".9"/>'
    for _ in range(15 if not back else 8):
        y = rnd.uniform(.2,.58); x = rnd.uniform(-.62,.62)*w*min(1,y*2)
        s += f'<ellipse cx="{x:.1f}" cy="{-L*y:.1f}" rx="{rnd.uniform(.7,1.3):.1f}" ry="{rnd.uniform(1.1,2):.1f}" fill="{f}" opacity=".62"/>'
    return s + '</g>'
def flower(k, seed, tilt=.86):
    rnd = random.Random(seed); s = f'<g transform="scale(1 {tilt})">'
    for a in (60,180,300): s += petal(k, a+rnd.uniform(-5,5), 21, rnd.uniform(96,104), rnd, True)
    for a in (0,120,240): s += petal(k, a+rnd.uniform(-5,5), 31, rnd.uniform(92,99), rnd)
    s += '<circle r="7" fill="#cfe08d"/>'
    for i in range(6):
        a = math.radians(i*60+28+rnd.uniform(-9,9)); R = rnd.uniform(40,49)
        x,y = R*math.sin(a), -R*math.cos(a)-7
        s += f'<path d="M0 0Q{x*.35:.1f} {y*.75-5:.1f} {x:.1f} {y:.1f}" fill="none" stroke="#eef3c4" stroke-width="2.3" stroke-linecap="round"/>'
        s += f'<g transform="translate({x:.1f} {y:.1f}) rotate({math.degrees(a)+90+rnd.uniform(-25,25):.0f})"><rect x="-2.7" y="-7.5" width="5.4" height="15" rx="2.7" fill="#a63d12"/><rect x="-1.5" y="-6" width="1.7" height="11" rx=".85" fill="#e27a35"/></g>'
    return s + '<path d="M0 0Q5 -26 13 -47" fill="none" stroke="#dbe79c" stroke-width="3.2" stroke-linecap="round"/><circle cx="13.3" cy="-49" r="4.4" fill="#b7567f"/></g>'
def bud(k, green=False):
    e,b,h,r,f = PAL[k]
    a,c = ("#c9dba0","#7fa65f") if green else (b,h)
    return f'''<path d="M0 0C-17 -16 -17 -52 0 -80C17 -52 17 -16 0 0Z" fill="{a}"/><path d="M0 0C-5 -22 -5 -54 0 -80C17 -52 17 -16 0 0Z" fill="{c}" opacity=".62"/><path d="M0 -2C-12 -22 -10 -50 0 -80" fill="none" stroke="{r}" stroke-opacity=".35"/><path d="M0 4C-9 -2 -12 -13 -10 -21C-3 -15 3 -15 10 -21C12 -13 9 -2 0 4Z" fill="#7fa65f"/>'''
def leaf(x,y,a,L,c="#5d8c56"):
    return f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0C-13 {-L*.3:.0f} -11 {-L*.72:.0f} 0 {-L}C12 {-L*.7:.0f} 12 {-L*.28:.0f} 0 0Z" fill="{c}"/><path d="M0 0L0 {-L*.94:.0f}" stroke="#b9d49b" stroke-opacity=".7" stroke-width="1.4"/></g>'
def write(n, vb, body, ks): (OUT/n).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><defs>{"".join(defs(k) for k in ks)}</defs>{body}</svg>')
for i,k in enumerate(PAL): write(f"lily-{k}.svg", "-106 -96 212 192", flower(k, 11+i*7), [k])
write("bud.svg", "-30 -92 60 132", '<path d="M0 0Q3 20 0 40" stroke="#5d8c56" stroke-width="4" fill="none"/>'+leaf(1,30,48,34)+bud("blush"), ["blush"])
write("petal.svg", "-26 -84 52 88", petal("pink",0,22,78,random.Random(5)), ["pink"])
# tall spray, flowers climbing a stem
g = '<g fill="none" stroke="#4c7a49" stroke-linecap="round"><path d="M250 900C235 680 300 520 235 300" stroke-width="9"/><path d="M262 610Q330 560 380 520M258 500Q190 460 135 440M262 420Q330 380 372 300M242 330Q200 250 150 205M238 310Q250 220 262 130" stroke-width="6"/></g>'
for a in [(246,850,-58,170),(248,800,55,190,"#6f9f63"),(247,735,-48,165,"#6f9f63"),(256,690,62,150),(262,570,-66,120),(262,460,75,105,"#6f9f63")]: g += leaf(*a)
place = lambda s,x,y,r,z: f'<g transform="translate({x} {y}) rotate({r}) scale({z})">{s}</g>'
g += place(bud("blush"),262,135,6,1.15)+place(bud("pink",True),150,208,-24,.95)+place(bud("blush"),372,304,28,1.2)
g += place(flower("white",31),385,515,24,1.12)+place(flower("blush",32),135,430,-22,1.2)+place(flower("pink",33),262,335,8,1.45)+place(flower("pink",34),225,610,-14,1.3)
write("spray.svg", "0 20 520 880", g, list(PAL))
# soft repeating backdrop; every flower stays inside the tile so it repeats cleanly
f = "".join(place(flower(k,n),x,y,r,z) for k,n,x,y,r,z in [("blush",41,120,125,-15,1.05),("pink",42,430,110,20,.8),("pink",43,250,340,35,.95),("blush",44,510,345,-28,.95),("blush",45,110,555,12,.85),("pink",46,425,575,-10,1.1)])
f += place(bud("blush"),285,175,24,.9)+place(bud("blush",True),45,340,-20,.8)+place(bud("blush"),270,560,-18,.8)
write("field.svg", "0 0 620 700", f, list(PAL))
# second spray, so the two sides of the page are not mirror images
g = '<g fill="none" stroke="#4c7a49" stroke-linecap="round"><path d="M270 900C300 690 215 540 275 350" stroke-width="9"/><path d="M258 640Q190 600 150 545M250 560Q330 520 392 455M266 420Q200 350 165 290M275 360Q290 270 330 190M272 380Q250 270 232 175" stroke-width="6"/></g>'
for a in [(275,860,54,175),(276,800,-56,185,"#6f9f63"),(270,725,50,160),(262,660,-64,135,"#6f9f63"),(252,560,-70,110),(262,470,72,105,"#6f9f63")]: g += leaf(*a)
g += place(bud("blush"),232,180,-6,1.2)+place(bud("pink"),332,195,18,1.1)
g += place(flower("blush",51),150,540,-18,1.25)+place(flower("white",52),165,285,-20,1.05)+place(flower("pink",53),395,450,22,1.3)+place(flower("blush",54),275,375,6,1.35)
write("spray-b.svg", "0 60 520 840", g, list(PAL))
# low clumps growing out of the grass
def clump(n, seed, W=600, H=330, count=7):
    rnd = random.Random(seed); stems = tops = blades = ""
    for i in range(count):
        x = 60+(W-120)*i/(count-1)+rnd.uniform(-14,14); h = rnd.uniform(110,215) if i%2 else rnd.uniform(65,125)
        tx = x+rnd.uniform(-24,24); y = H-h
        stems += f'<path d="M{x:.0f} {H}Q{x:.0f} {H-h*.5:.0f} {tx:.0f} {y:.0f}" stroke="#4c7a49" stroke-width="4.5" fill="none"/>'
        for s in (-1,1): blades += leaf(round(x),H,round(s*rnd.uniform(18,48)),rnd.uniform(65,115),rnd.choice(["#5d8c56","#6f9f63","#82ad70"]))
        blades += leaf(round(x),round(H-h*.35),round(rnd.choice((-1,1))*rnd.uniform(40,60)),rnd.uniform(38,58),"#6f9f63")
        tops += place(bud("blush"),tx,y,rnd.uniform(-14,14),.62) if i%4==3 else place(flower(["pink","blush","white"][i%3],seed+i),tx,y,rnd.uniform(-25,25),rnd.uniform(.5,.68))
    write(n, f"0 0 {W} {H}", stems+blades+tops, list(PAL))
clump("clump-a.svg", 70); clump("clump-b.svg", 90)
def giraffe(n, dy, hs, wear):
    neck = [(94,150,10,12),(79,190,9,12),(106,214,11,13)]
    spots = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}"/>' for x,y,a,b in neck if y>146+dy)
    head = f'''<g transform="translate(82 {82+dy}) scale({hs}) translate(-82 -82)"><path d="M66 44L62 18M100 44L104 18" stroke="#ffb3d1" stroke-width="8"/><circle cx="62" cy="16" r="8" fill="#a8205f"/><circle cx="104" cy="16" r="8" fill="#a8205f"/><path d="M42 62Q12 44 8 68Q22 84 44 76Z" fill="#f58ab8"/><path d="M122 62Q152 44 156 68Q142 84 120 76Z" fill="#f58ab8" class="ear"/><path d="M42 72Q42 36 82 36Q122 36 122 72Q122 128 82 128Q42 128 42 72Z" fill="#ffb3d1"/><ellipse cx="82" cy="108" rx="32" ry="23" fill="#ffe6ef"/><g class="eye"><circle cx="62" cy="75" r="7.500" fill="#4a0d2c"/><circle cx="102" cy="75" r="7.500" fill="#4a0d2c"/><circle cx="64.500" cy="72" r="2.600" fill="#fff"/><circle cx="104.500" cy="72" r="2.600" fill="#fff"/></g><circle cx="49" cy="92" r="7" fill="#ff7fb0" opacity=".6"/><circle cx="115" cy="92" r="7" fill="#ff7fb0" opacity=".6"/><path d="M72 111Q82 121 92 111" fill="none" stroke="#a8205f" stroke-width="3.500"/><circle cx="74" cy="101" r="2" fill="#a8205f"/><circle cx="90" cy="101" r="2" fill="#a8205f"/>{place(flower(*wear),120,44,14,.36)}</g>'''
    b = f'''<style>.neck{{transform-origin:100px 280px;animation:n 6s ease-in-out infinite alternate}}.eye{{transform-origin:82px 75px;animation:b 5s infinite}}.ear{{transform-origin:122px 68px;animation:e 7s infinite}}.tail{{transform-origin:194px 292px;animation:t 2.600s ease-in-out infinite alternate}}@keyframes n{{from{{transform:rotate(-2deg)}}to{{transform:rotate(3deg)}}}}@keyframes b{{0%,95%,100%{{transform:scaleY(1)}}97.5%{{transform:scaleY(.1)}}}}@keyframes e{{0%,90%,100%{{transform:none}}94%{{transform:rotate(-16deg)}}}}@keyframes t{{from{{transform:rotate(-5deg)}}to{{transform:rotate(9deg)}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<ellipse cx="138" cy="410" rx="92" ry="11" fill="#5c7f4b" opacity=".32"/><g stroke-linecap="round" stroke-linejoin="round"><g class="tail"><path d="M194 292Q226 310 214 352" fill="none" stroke="#f58ab8" stroke-width="7"/><circle cx="213" cy="358" r="9" fill="#a8205f"/></g>
<g fill="#f58ab8"><rect x="90" y="320" width="22" height="86" rx="10"/><rect x="160" y="320" width="22" height="86" rx="10"/></g><g fill="#a8205f"><path d="M90 392H112V400Q112 406 106 406H96Q90 406 90 400ZM160 392H182V400Q182 406 176 406H166Q160 406 160 400Z"/></g><g fill="#ffb3d1"><rect x="68" y="320" width="24" height="92" rx="10"/><rect x="180" y="316" width="24" height="96" rx="10"/><path d="M66 292Q66 246 136 252Q207 250 207 304Q207 352 136 352Q66 352 66 292Z"/></g><g fill="#a8205f"><path d="M68 397H92V406Q92 412 86 412H74Q68 412 68 406ZM180 397H204V406Q204 412 198 412H186Q180 412 180 406Z"/></g>
<g class="neck"><path d="M62 {100+dy}L110 {100+dy}Q112 {190+dy*.5:.0f} 134 262Q128 312 96 312Q66 312 66 286Z" fill="#ffb3d1"/><g fill="#ee5f9d">{spots}</g>{head}</g>
<g fill="#ee5f9d"><ellipse cx="86" cy="262" rx="11" ry="13"/><ellipse cx="126" cy="288" rx="15" ry="13"/><ellipse cx="166" cy="280" rx="14" ry="12"/><ellipse cx="90" cy="306" rx="12" ry="11"/><ellipse cx="146" cy="324" rx="15" ry="11"/><ellipse cx="188" cy="312" rx="10" ry="12"/></g></g>'''
    write(n, f"-16 {max(-12,dy-22)} 268 {424-max(-12,dy-22)}", b, [wear[0]])
giraffe("giraffe.svg", 0, 1, ("white",61)); giraffe("giraffe-baby.svg", 84, 1.16, ("pink",62))
