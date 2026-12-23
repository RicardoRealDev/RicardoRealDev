"""Peças comuns dos SVGs: texto em contorno (não depende de fonte instalada) e keyframes."""
import re
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
AQUI=Path(__file__).parent
PLACA,TINTA,FRACO,TELA,AMBAR="#17493f","#F1F5EC","#A9C6BB","#04110d","#FFE3AE"
CORES={"JavaScript":"#FFD52E","React":"#2BD4F0","Next.js":"#F2F2EA","Supabase":"#3DF0A0","IA (LLMs)":"#B07BFF","Python":"#FF9130","TypeScript":"#5B98FF","Three.js":"#FF7FC0","Tailwind":"#E8B98A","MongoDB":"#FF5443","Flask":"#C6F03E"}
_f={k:TTFont(AQUI/f"{k}.ttf") for k in("Bold","SemiBold","Medium")}
class Svg:
    def __init__(s,w,h,dur):s.w,s.h,s.T=w,h,dur;s.gl={};s.css=[];s.b=[];s.n=0
    def add(s,*x):s.b+=x
    def medir(s,t,size,w="SemiBold"):
        f=_f[w];cm=f.getBestCmap();return sum(f["hmtx"][cm[ord(c)]][0] for c in t)*size/f["head"].unitsPerEm
    def texto(s,t,x,y,size,w="SemiBold",cor=TINTA,al="start",cls=""):
        f=_f[w];cm=f.getBestCmap();gs=f.getGlyphSet();k=size/f["head"].unitsPerEm
        x-={"start":0,"middle":.5,"end":1}[al]*s.medir(t,size,w);cx=0;o=[]
        for c in t:
            n=cm[ord(c)];g=w[0]+str(f.getGlyphID(n))
            if g not in s.gl:
                p=SVGPathPen(gs,ntos=lambda v:str(round(v)));gs[n].draw(TransformPen(p,(1,0,0,-1,0,0)));s.gl[g]=p.getCommands()
            if s.gl[g]:o.append(f'<use href="#{g}" x="{round(cx)}"/>')
            cx+=gs[n].width
        r=f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})" fill="{cor}">{"".join(o)}</g>'
        return f'<g class="{cls}">{r}</g>' if cls else r
    def kf(s,stops,dur=None,ease="ease-out",delay=0,origem=None):
        """stops: [(segundos, 'css')]. Devolve a classe que toca esses quadros em laço."""
        T=dur or s.T;s.n+=1;c=f"a{s.n}"
        s.css.append(f"@keyframes {c}{{"+"".join(f"{t/T*100:.2f}%{{{v}}}" for t,v in stops)+"}"+f".{c}{{animation:{c} {T:g}s {ease} {delay:g}s infinite"+(f";transform-box:fill-box;transform-origin:{origem}" if origem else "")+"}")
        return c
    def surge(s,t,fim=None,de="translateY(8px)",d=.3,ease="cubic-bezier(.2,.9,.3,1.2)",origem=None):
        """aparece em t e some perto do fim do laço"""
        f=fim or s.T-.5
        return s.kf([(0,f"opacity:0;transform:{de}"),(t,f"opacity:0;transform:{de}"),(t+d,"opacity:1;transform:none"),(f,"opacity:1;transform:none"),(min(s.T,f+.3),"opacity:0;transform:none"),(s.T,"opacity:0;transform:none")],ease=ease,origem=origem)
    def smil(s,attr,vals,dur=None,times=None):
        kt=f' keyTimes="{";".join(f"{x:.4f}" for x in times)}"' if times else ""
        return f'<animate attributeName="{attr}" dur="{dur or s.T:g}s" repeatCount="indefinite"{kt} values="{";".join(vals)}"/>'
    def sai(s,titulo,desc):
        d="".join(f'<path id="{g}" d="{p}"/>' for g,p in s.gl.items() if p)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" role="img" aria-labelledby="t d"><title id="t">{titulo}</title><desc id="d">{desc}</desc>'
          f'<style>{"".join(s.css)}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs>{d}<clipPath id="tela"><rect width="312" height="176" rx="9"/></clipPath></defs>{"".join(s.b)}</svg>')
    def salvar(s,arq,titulo,desc):
        """grava a versão animada e, em parado/, a imagem fixa para quem prefere menos movimento"""
        t=s.sai(titulo,desc);arq.parent.mkdir(parents=True,exist_ok=True);arq.write_text(t,encoding="utf-8")
        q=arq.parent/"parado";q.mkdir(exist_ok=True)
        t=re.sub(r"<animate [^>]*/>","",re.sub(r"<style>.*?</style>","",t));(q/arq.name).write_text(re.sub(r' class="[^"]*"',"",t),encoding="utf-8")
