"""Gera assets/projetos/*.svg. Uso: pip install fonttools && python fonte/cartoes.py"""
from math import sin,cos,pi,hypot
from pathlib import Path
from svgkit import *
SAIDA=Path(__file__).parent.parent/"assets"/"projetos"
OFF="#1c3b33"
def quorum(s):
    seats=[]
    for r,n in((56,8),(80,11),(104,14)):
        for i in range(n):
            a=pi*(1-(i+.5)/n);seats.append((156+r*cos(a),128-r*sin(a)))
    seats.sort(key=lambda p:(p[0]*7.3+p[1]*13.1)%31)
    for i,(x,y) in enumerate(seats):
        t=.4+i*.12;c="#FF7A62" if i%5==3 else "#3DF0A0"
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{OFF}"/><circle class="{s.surge(t,de="scale(.2)",origem="center",d=.25)}" cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{c}"/>')
    q=2.9
    s.add(f'<rect x="36" y="146" width="240" height="12" rx="6" fill="{OFF}"/>')
    c=s.kf([(0,"transform:scaleX(0)"),(.4,"transform:scaleX(0)"),(.4+33*.12,"transform:scaleX(1)"),(s.T-.4,"transform:scaleX(1)"),(s.T-.05,"transform:scaleX(0)"),(s.T,"transform:scaleX(0)")],ease="linear",origem="left center")
    s.add(f'<rect class="{c}" x="36" y="146" width="240" height="12" rx="6" fill="{AMBAR}"/><rect x="185" y="139" width="4" height="26" rx="2" fill="{TINTA}"/>')
    s.add(s.texto("quórum",156,124,21,"Bold",AMBAR,"middle",s.surge(q,de="scale(.4)",origem="center")))
def sigar(s):
    s.add('<rect y="118" width="312" height="58" fill="#12382a"/>')
    for i in range(-9,10):s.add(f'<path d="M{156+i*10} 118L{156+i*46} 176" stroke="#1f5a41" stroke-width="3"/>')
    c=s.kf([(0,"transform:translateY(70px)"),(2.6,"transform:none"),(s.T-.6,"transform:none"),(s.T,"transform:translateY(70px)")])
    s.b.insert(len(s.b)-20,f'<circle class="{c}" cx="58" cy="46" r="24" fill="{AMBAR}"/>')
    hs=[26,38,31,52,47,68,79,96];pts=[]
    for i,h in enumerate(hs):
        x=38+i*32;t=.5+i*.22;b=140
        c=s.kf([(0,"transform:scaleY(0)"),(t,"transform:scaleY(0)"),(t+.55,"transform:scaleY(1.08)"),(t+.8,"transform:scaleY(1)"),(s.T-.6,"transform:scaleY(1)"),(s.T-.1,"transform:scaleY(0)"),(s.T,"transform:scaleY(0)")],origem="center bottom")
        lv="".join(f'M{x} {b-y}q{sg*13} -2 {sg*15} -13q{-sg*13} 0 {-sg*15} 13' for k,y in enumerate(range(8,h-8,13)) for sg in((1,-1) if k%2 else(-1,1)))
        s.add(f'<g class="{c}"><path d="M{x} {b}V{b-h}" stroke="#3DF0A0" stroke-width="4" stroke-linecap="round"/><path d="{lv}" fill="#3DF0A0"/></g>');pts.append((x,b-h-10))
    d="M"+"L".join(f"{x} {y}" for x,y in pts)
    c=s.kf([(0,"stroke-dashoffset:1"),(2.7,"stroke-dashoffset:1"),(4.3,"stroke-dashoffset:0"),(s.T-.6,"stroke-dashoffset:0;opacity:1"),(s.T-.3,"stroke-dashoffset:0;opacity:0"),(s.T,"stroke-dashoffset:1;opacity:0")],ease="ease-in-out")
    s.add(f'<path class="{c}" pathLength="1" d="{d}" fill="none" stroke="{TINTA}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="1 2"/>')
    for i,(x,y) in enumerate(pts):s.add(f'<circle class="{s.surge(2.7+i*.22,de="scale(0)",origem="center",fim=s.T-.6)}" cx="{x}" cy="{y}" r="5" fill="{AMBAR}"/>')
def flash(s):
    pit=.56
    def P(x,y,z): # câmera um pouco acima da mesa
        Y,Z=y*cos(pit)-z*sin(pit),z*cos(pit)+y*sin(pit);k=340/(340+Z);return 156+x*k,146+Y*k
    def tampa(a,k=1.):
        w=78*k;L=92;o=(1-k)*46
        q=[(-w,-(o)*sin(a),70+o*cos(a)),(w,-(o)*sin(a),70+o*cos(a)),(w,-(L-o)*sin(a),70+(L-o)*cos(a)),(-w,-(L-o)*sin(a),70+(L-o)*cos(a))]
        return " ".join("%.1f,%.1f"%P(*p) for p in q)
    ks=[0,.05,.2,.93,1];an=[pi,pi,pi*.44,pi*.44,pi]
    import bisect
    ts=[i/40 for i in range(41)]
    def at(t):
        i=min(max(bisect.bisect(ks,t)-1,0),3);u=(t-ks[i])/(ks[i+1]-ks[i]);u=u*u*(3-2*u);return an[i]+(an[i+1]-an[i])*u
    base=" ".join("%.1f,%.1f"%P(*p) for p in[(-84,4,-32),(84,4,-32),(84,4,72),(-84,4,72)])
    s.add(f'<polygon points="{base}" fill="#33564c"/>')
    for r in range(4):
        z=54-r*17
        s.add("".join('<polygon points="%s" fill="#0d2a23"/>'%" ".join("%.1f,%.1f"%P(*p) for p in[(x,3,z),(x+13,3,z),(x+13,3,z-12),(x,3,z-12)]) for x in range(-74,70,16)))
    s.add(f'<polygon points="{tampa(pi*.44)}" fill="#4a7568">{s.smil("points",[tampa(at(t)) for t in ts],times=ts)}</polygon>')
    c=s.kf([(0,"opacity:0"),(1.3,"opacity:0"),(1.6,"opacity:1"),(s.T-.7,"opacity:1"),(s.T-.55,"opacity:0"),(s.T,"opacity:0")])
    s.add(f'<polygon class="{c}" points="{tampa(pi*.44,.9)}" fill="#FF7FC0" fill-opacity=".28"/>')
    c=s.kf([(0,"opacity:0;transform:translateY(46px) scale(.1)"),(1.6,"opacity:0;transform:translateY(46px) scale(.1)"),(2.4,"opacity:1;transform:none"),(s.T-1.1,"opacity:1;transform:none"),(s.T-.65,"opacity:0;transform:translateY(46px) scale(.1)"),(s.T,"opacity:0;transform:translateY(46px) scale(.1)")],ease="cubic-bezier(.2,.8,.2,1)",origem="center")
    R=46;g=[f'<g class="{c}"><circle cx="156" cy="62" r="{R}" fill="#2a0f22" stroke="#FF7FC0" stroke-width="3"/>']
    for k in(-.62,-.22,.22,.62):
        y=62+R*k;w=R*(1-k*k)**.5;g.append(f'<ellipse cx="156" cy="{y:.1f}" rx="{w:.1f}" ry="{w*.13:.1f}" fill="none" stroke="#FF7FC0" stroke-width="1.8" stroke-opacity=".75"/>')
    N=48
    for m in range(5):
        v=[f"{abs(R*cos(pi*(m/5+i/N))):.1f}" for i in range(N+1)]
        g.append(f'<ellipse cx="156" cy="62" rx="{v[0]}" ry="{R}" fill="none" stroke="#FF7FC0" stroke-width="2">{s.smil("rx",v,dur=4)}</ellipse>')
    # órbita
    for j,cor in enumerate(("#FFD52E","#3DF0A0")):
        px=[f"{156+78*cos(2*pi*(i/N+j/2)):.1f}" for i in range(N+1)];py=[f"{62+20*sin(2*pi*(i/N+j/2))-14*cos(2*pi*(i/N+j/2)):.1f}" for i in range(N+1)]
        g.append(f'<circle r="8" cx="{px[0]}" cy="{py[0]}" fill="{cor}">{s.smil("cx",px,dur=4)}{s.smil("cy",py,dur=4)}</circle>')
    s.add("".join(g)+"</g>")
def almoxa(s):
    N=18;R=46;hh=46;pit=.52;cx,cy=86,66
    pr=lambda a,z:(cx+R*cos(a),cy+R*sin(a)*pit-z)
    f=lambda ps:" ".join("%.1f,%.1f"%p for p in ps)
    fr=[pi/2*i/N for i in range(N+1)]
    def face(off):return [f([pr(p+off,hh/2),pr(p+off+pi/2,hh/2),pr(p+off+pi/2,-hh/2),pr(p+off,-hh/2)]) for p in fr]
    def fita(off):
        o=[]
        for p in fr:
            A,B=pr(p+off,0),pr(p+off+pi/2,0);q=lambda u,z:(A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u-z)
            o.append(f([q(.4,hh/2),q(.6,hh/2),q(.6,hh/2-16),q(.4,hh/2-16)]))
        return o
    top=[f([pr(p+k*pi/2,hh/2) for k in range(4)]) for p in fr]
    def tom(off):
        o=[]
        for p in fr:
            n=p+off+pi/4;l=.62+.3*max(0,cos(n-2.3));o.append("rgb(%d,%d,%d)"%(232*l,176*l,118*l))
        return o
    D=2.4
    # duas faces visíveis em qualquer ângulo; um quarto de volta fecha o laço
    for off in(0,pi/2):
        v,t,c=face(off),fita(off),tom(off)
        s.add(f'<polygon points="{v[9]}" fill="{c[9]}">{s.smil("points",v,D)}{s.smil("fill",c,D)}</polygon><polygon points="{t[9]}" fill="#F6E3C0" fill-opacity=".75">{s.smil("points",t,D)}</polygon>')
    s.add(f'<polygon points="{top[9]}" fill="#F0C48F">{s.smil("points",top,D)}</polygon>')
    for x,y,a,b in((22,18,1,1),(150,18,-1,1),(22,150,1,-1),(150,150,-1,-1)):s.add(f'<path d="M{x} {y+b*20}V{y}H{x+a*20}" fill="none" stroke="{TINTA}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    c=s.kf([(0,"transform:none;opacity:0"),(.5,"transform:none;opacity:1"),(1.3,"transform:translateY(116px);opacity:1"),(2.1,"transform:none;opacity:1"),(2.3,"transform:none;opacity:0"),(s.T,"transform:none;opacity:0")],ease="ease-in-out")
    s.add(f'<g class="{c}" opacity="0"><rect x="26" y="26" width="120" height="4" rx="2" fill="#B07BFF"/><rect x="26" y="30" width="120" height="16" fill="#B07BFF" fill-opacity=".25"/></g>')
    for i,(r,v) in enumerate((("Nome","Caixa média"),("Código","CX-204"),("Qtd.","12"),("Preço","R$ 8,90"))):
        y=20+i*37;t=2.1+i*.5
        s.add(s.texto(r,172,y+13,14,"Medium",FRACO),f'<rect x="172" y="{y+31}" width="124" height="2" fill="{OFF}"/>')
        c=s.kf([(0,"transform:scaleX(0)"),(t,"transform:scaleX(0)"),(t+.35,"transform:scaleX(1)"),(s.T-.6,"transform:scaleX(1);opacity:1"),(s.T-.3,"transform:scaleX(1);opacity:0"),(s.T,"transform:scaleX(0);opacity:0")],origem="left center")
        s.add(f'<rect class="{c}" x="172" y="{y+31}" width="124" height="2" fill="#B07BFF"/>',s.texto(v,296,y+25,18,"SemiBold",TINTA,"end",s.surge(t+.15,de="translateX(-10px)")))
def garimpo(s):
    pr=[129,98,142,74,119,86];best=3
    pos=[(12+i%3*98,10+i//3*80) for i in range(6)]
    cab=["M-11 -22l4 -9 4 5 4 -9 4 8 7 -3 -1 9z","M-10 -21q10 -14 20 0z","M-12 -20l-4 -12 9 6 7 -8 7 8 9 -6 -4 12z"]
    for i,(x,y) in enumerate(pos):
        b=i==best;cor=["#2BD4F0","#FFD52E","#FF7FC0","#3DF0A0","#FF9130","#5B98FF"][i]
        fim=s.T-.5
        c=s.kf([(0,"opacity:1"),(4.4,"opacity:1"),(4.8,"opacity:1" if b else "opacity:.18"),(fim,"opacity:1" if b else "opacity:.18"),(s.T,"opacity:1")])
        s.add(f'<g class="{c}"><rect x="{x}" y="{y}" width="92" height="74" rx="7" fill="#12302a"/><g transform="translate({x+24} {y+44})" fill="{cor}"><path d="{cab[i%3]}"/><circle cy="-15" r="9"/><path d="M-9 -5H9L12 10H5V20H1V12H-1V20H-5V10H-12Z"/><rect x="-14" y="21" width="28" height="4" rx="2" fill="{FRACO}"/></g>{s.texto(f"R$ {pr[i]}",x+86,y+45,18,"SemiBold",TINTA,"end")}</g>')
    x,y=pos[best]
    s.add(f'<rect class="{s.surge(4.5,de="scale(1.25)",origem="center")}" x="{x-1}" y="{y-1}" width="94" height="76" rx="8" fill="none" stroke="{AMBAR}" stroke-width="4"/>')
    ordem=[0,1,2,5,4,3];st=[];t=.3
    for k in ordem:
        px,py=pos[k];v=f"transform:translate({px+26}px,{py+36}px)";st+=[(t,v),(t+.38,v)];t+=.68
    st=[(0,st[0][1]+";opacity:0")]+[(a,v+";opacity:1") for a,v in st]+[(4.7,st[-1][1]+";opacity:0"),(s.T,st[0][1]+";opacity:0")]
    s.add(f'<g class="{s.kf(st,ease="cubic-bezier(.5,0,.2,1)")}" opacity="0"><circle r="30" fill="#B07BFF" fill-opacity=".18" stroke="{TINTA}" stroke-width="5"/><path d="M22 22L40 40" stroke="{TINTA}" stroke-width="8" stroke-linecap="round"/></g>')
def corretor(s):
    L=[("class Carro extends Veiculo {",0,"#B07BFF"),("private int portas;",1,TINTA),("public void ligar() {",1,TINTA),("super.ligar();",2,TINTA),("portas = null;",2,TINTA),("}",1,TINTA)]
    for i,(t,k,cor) in enumerate(L):
        y=30+i*25;x=20+k*18;w=s.medir(t,17)+6;a=.3+i*.36
        c=s.kf([(0,f"transform:none"),(a,"transform:none"),(a+.34,f"transform:translateX({w:.0f}px)"),(s.T-.4,f"transform:translateX({w:.0f}px)"),(s.T-.35,"transform:none"),(s.T,"transform:none")],ease="steps(12)")
        s.add(s.texto(t,x,y,17,"Medium",cor),f'<rect class="{c} capa" x="{x-3}" y="{y-17}" width="{w+4:.0f}" height="24" fill="{TELA}" transform="translate({w:.0f} 0)"/>')
    x0=56;w=s.medir("portas = null;",17);y=136
    ond="M%d %d"%(x0,y)+"".join("q4 %d 8 0"%(6 if j%2 else -6) for j in range(int(w/8)))
    c=s.kf([(0,"stroke-dashoffset:1"),(3.1,"stroke-dashoffset:1"),(3.6,"stroke-dashoffset:0"),(s.T-.5,"stroke-dashoffset:0;opacity:1"),(s.T-.4,"stroke-dashoffset:0;opacity:0"),(s.T,"stroke-dashoffset:1;opacity:0")])
    s.add(f'<path class="{c}" pathLength="1" stroke-dasharray="1 2" d="{ond}" fill="none" stroke="#FF5443" stroke-width="3"/>')
    for j,y in enumerate((49,74,99)):
        s.add(f'<path class="{s.surge(2.7+j*.2,de="scale(0)",origem="center",fim=s.T-.5)}" d="M196 {y}l6 7 12 -14" fill="none" stroke="#3DF0A0" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    c=s.kf([(0,"opacity:0;transform:scale(2.6) rotate(14deg)"),(4.1,"opacity:0;transform:scale(2.6) rotate(14deg)"),(4.4,"opacity:1;transform:rotate(-9deg)"),(s.T-.5,"opacity:1;transform:rotate(-9deg)"),(s.T-.3,"opacity:0;transform:rotate(-9deg)"),(s.T,"opacity:0;transform:rotate(-9deg)")],ease="cubic-bezier(.5,0,.8,.4)",origem="center")
    s.add(f'<g class="{c}"><circle cx="258" cy="112" r="37" fill="{TELA}" stroke="#FF9130" stroke-width="5"/>{s.texto("8,5",258,123,33,"Bold","#FF9130","middle")}</g>')
def bot(s):
    def bolha(t,y,dir,a,cor,ct):
        w=s.medir(t,18)+28;x=296-w if dir else 16
        s.add(f'<g class="{s.surge(a,de="translateY(14px) scale(.8)",origem="right bottom" if dir else "left bottom",fim=s.T-.5)}"><rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="34" rx="17" fill="{cor}"/><rect x="{(x+w-17) if dir else x:.0f}" y="{y+17}" width="17" height="17" rx="4" fill="{cor}"/>{s.texto(t,x+14,y+23,18,"SemiBold",ct)}</g>')
    bolha("Oi! Como funciona o curso?",12,0,.3,"#28483f",TINTA)
    for y,a,b in((54,1.2,2.3),(94,2.6,3.5)):
        c=s.kf([(0,"opacity:0"),(a,"opacity:0"),(a+.1,"opacity:1"),(b,"opacity:1"),(b+.05,"opacity:0"),(s.T,"opacity:0")],ease="linear")
        s.add(f'<g class="{c}" opacity="0"><rect x="232" y="{y}" width="64" height="34" rx="17" fill="#F2F2EA" fill-opacity=".25"/>'+"".join(f'<circle class="{s.kf([(0,"transform:none"),(.2,"transform:translateY(-6px)"),(.4,"transform:none"),(.8,"transform:none")],dur=.8,delay=j*.13)}" cx="{250+j*14}" cy="{y+17}" r="4" fill="{TINTA}"/>' for j in range(3))+"</g>")
    bolha("Oi, Ana!",54,1,2.3,"#F2F2EA","#0c2620");bolha("Te explico em três passos",94,1,3.5,"#F2F2EA","#0c2620");bolha("Quer o link de inscrição?",134,1,4.3,"#3DF0A0","#0c2620")
def fopag(s):
    s.add(f'<path d="M20 14H92L112 34V162H20Z" fill="#F2EFE4"/><path d="M92 14V34H112Z" fill="#C9C4B2"/>',s.texto("PDF",28,38,20,"Bold","#D8432F"))
    cols=[172,216,260];cor="#C6F03E"
    s.add(f'<rect x="164" y="14" width="136" height="148" rx="5" fill="#12302a"/><rect x="164" y="14" width="136" height="22" rx="5" fill="#2f6a4c"/>')
    for k in range(1,3):s.add(f'<path d="M{164+k*45} 14V162" stroke="{TELA}" stroke-width="2"/>')
    for r in range(5):s.add(f'<path d="M164 {36+r*25.2:.1f}H300" stroke="{TELA}" stroke-width="2"/>')
    for r in range(5):
        y=52+r*21;ty=43+r*25.2
        for k,(x,w) in enumerate(((28,30),(62,20),(86,18))):
            t=.7+r*.55+k*.09;dx,dy=cols[k]-x,ty-y
            s.add(f'<rect x="{x}" y="{y}" width="{w}" height="9" rx="2" fill="#8c927f"/>')
            c=s.kf([(0,"transform:none;opacity:0"),(t,"transform:none;opacity:0"),(t+.05,"transform:none;opacity:1"),(t+.6,f"transform:translate({dx}px,{dy:.1f}px);opacity:1"),(s.T-.6,f"transform:translate({dx}px,{dy:.1f}px);opacity:1"),(s.T-.3,f"transform:translate({dx}px,{dy:.1f}px);opacity:0"),(s.T,"transform:none;opacity:0")],ease="cubic-bezier(.5,0,.2,1)")
            s.add(f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="11" rx="2" fill="{cor}" transform="translate({dx} {dy:.1f})"/>')
    c=s.kf([(0,"transform:none;opacity:0"),(.4,"transform:none;opacity:1"),(3.4,"transform:translateY(112px);opacity:1"),(3.7,"transform:translateY(112px);opacity:0"),(s.T,"transform:none;opacity:0")],ease="linear")
    s.add(f'<rect class="{c}" opacity="0" x="12" y="44" width="108" height="5" rx="2.5" fill="#FF9130"/>')
    s.add(f'<g class="{s.surge(4.2,de="scale(0)",origem="center")}"><circle cx="292" cy="152" r="17" fill="#3DF0A0"/><path d="M284 152l6 7 11 -13" fill="none" stroke="#0c2620" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></g>')
def aprenda(s):
    tb=[(16,16,"#FF9130"),(16,100,"#2BD4F0"),(112,58,"#FF5443")]
    # linhas do documento: (recuo, largura, tabela de origem)
    doc=[(0,112,0),(0,84,0),(0,52,2),(20,96,2),(20,70,2),(0,58,1),(20,88,1),(20,64,1),(0,94,0)]
    ida,volta=2.0,s.T-1.1
    f0=s.kf([(0,"opacity:1"),(ida-.2,"opacity:1"),(ida+.1,"opacity:0"),(volta+.7,"opacity:0"),(s.T,"opacity:1")])
    s.add(f'<g class="{f0}" opacity="0"><path d="M88 42H100V84H112M88 126H100V96H112" fill="none" stroke="{FRACO}" stroke-width="3"/>'+"".join(f'<rect x="{x}" y="{y}" width="72" height="60" rx="5" fill="#12302a"/><rect x="{x}" y="{y}" width="72" height="13" rx="4" fill="{c}"/>' for x,y,c in tb)+"</g>")
    f1=s.kf([(0,"opacity:0"),(ida+.5,"opacity:0"),(ida+.9,"opacity:1"),(volta,"opacity:1"),(volta+.3,"opacity:0"),(s.T,"opacity:0")])
    s.add(f'<g class="{f1}">{s.texto("{",80,40,36,"Bold",AMBAR)}{s.texto("}",80,164,36,"Bold",AMBAR)}</g>')
    cont=[0,0,0]
    for i,(rec,w,k) in enumerate(doc):
        x,y,c=tb[k];j=cont[k];cont[k]+=1;sx,sy=x+8,y+20+j*13;dx,dy=110+rec,22+i*15;a=ida+i*.09
        A=f"transform:translate({sx}px,{sy}px) scaleX({56/w:.3f})";B=f"transform:translate({dx}px,{dy}px)"
        cl=s.kf([(0,A),(a,A),(a+.7,B),(volta+i*.03,B),(volta+.6+i*.03,A),(s.T,A)],ease="cubic-bezier(.6,0,.2,1)")
        s.add(f'<rect class="{cl}" width="{w}" height="8" rx="3" fill="{c}" transform="translate({dx} {dy})"/>')
P=[("quorum","Quórum Digital",0,quorum,7,["Reuniões e votações de conselhos,","com videochamada, quórum ao vivo","e ata automática."],["React","TypeScript","Tailwind","Supabase"]),
("sigar","SIGAR",1,sigar,7,["Fluxo de caixa, lucro e","comparação de investimentos","para propriedades rurais."],["React","TypeScript","Tailwind","Supabase"]),
("flashclip","FlashClip",1,flash,8,["Site de evento com cursos","apresentados em 3D, inscrição","e painel administrativo."],["JavaScript","Three.js","Supabase"]),
("almoxa","Almoxá",1,almoxa,7.2,["Estoque em que a IA lê a foto do","produto ou a nota de compra e","preenche o cadastro."],["IA (LLMs)","React","TypeScript","Tailwind","Supabase"]),
("garimpo","Garimpo de figures",0,garimpo,7,["Agente que compara o preço da","mesma action figure entre","vendedores."],["IA (LLMs)","React","TypeScript"]),
("corretor","Corretor de provas",0,corretor,7.5,["Corrige provas de POO em Java e","devolve nota, justificativa e","código comentado."],["IA (LLMs)","Python"]),
("bot-dm","Bot de DM",0,bot,7.5,["Responde o primeiro contato no","Instagram pela API oficial","da Meta."],["Next.js","React","TypeScript","Supabase"]),
("fopag","FOPAG Importer",0,fopag,6.5,["Lê a folha de pagamento em PDF","e devolve a planilha preenchida","para conferência."],["Python","Flask"]),
("aprenda","Catálogo Aprenda+",0,aprenda,6.5,["Catálogo de cursos migrado de","tabelas relacionais para","documentos."],["Python","MongoDB"])]
for arq,nome,eq,cena,T,desc,tec in P:
    # 10 de folga embaixo, para os cartões empilhados no celular
    s=Svg(340,386,T);s.add(f'<rect width="340" height="376" rx="16" fill="{PLACA}"/><g transform="translate(14 14)"><rect x="-3" y="-3" width="318" height="182" rx="11" fill="#0c2620"/><rect width="312" height="176" rx="9" fill="{TELA}"/><g clip-path="url(#tela)">')
    cena(s);s.add("</g></g>",s.texto(nome,16,226,26,"Bold"))
    if eq:s.add(s.texto("em equipe",324,225,16,"Medium",FRACO,"end"))
    for i,l in enumerate(desc):s.add(s.texto(l,16,250+i*21,17.5,"Medium","#D3E2DA"))
    x,y=16,322
    for i,t in enumerate(tec):
        w=s.medir(t,16)+23
        if x+w>328:x=16;y+=28
        c=CORES[t];cl=s.kf([(0,"opacity:0"),(.2+i*.25,"opacity:0"),(.35+i*.25,"opacity:1"),(1.1+i*.25,"opacity:.35"),(1.8+i*.25,"opacity:1"),(T-.4,"opacity:1"),(T,"opacity:0")])
        s.add(f'<circle cx="{x+7:.1f}" cy="{y}" r="6" fill="{TELA}" stroke="{c}" stroke-width="3"/><circle class="{cl}" cx="{x+7:.1f}" cy="{y}" r="4.5" fill="{c}"/>',s.texto(t,x+18,y+5.5,16,"SemiBold",TINTA));x+=w+9
    s.salvar(SAIDA/f"{arq}.svg",nome," ".join(desc)+" Feito com "+", ".join(tec)+".")
