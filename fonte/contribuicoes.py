"""Desenha assets/contribuicoes.svg: um ano de contribuições em barras 3D.
python fonte/contribuicoes.py            usa os dados salvos em contribuicoes.json
python fonte/contribuicoes.py --buscar   atualiza os dados na API do GitHub (precisa de GITHUB_TOKEN)"""
import json,os,sys,urllib.request
from datetime import date,timedelta
from svgkit import *
DADOS=AQUI/"contribuicoes.json"
def buscar():
    q="query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionLevel}}}}}}"
    r=urllib.request.Request("https://api.github.com/graphql",json.dumps({"query":q,"variables":{"u":os.environ["GITHUB_REPOSITORY_OWNER"]}}).encode(),{"Authorization":"bearer "+os.environ["GITHUB_TOKEN"],"Content-Type":"application/json"})
    c=json.load(urllib.request.urlopen(r,timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    n={"NONE":0,"FIRST_QUARTILE":1,"SECOND_QUARTILE":2,"THIRD_QUARTILE":3,"FOURTH_QUARTILE":4}
    DADOS.write_text(json.dumps({"total":c["totalContributions"],"dias":[[d["date"],n[d["contributionLevel"]]] for w in c["weeks"] for d in w["contributionDays"]]},separators=(",",":")))
if "--buscar" in sys.argv:buscar()
D=json.loads(DADOS.read_text());dias=[(date.fromisoformat(d),n) for d,n in D["dias"]];total=D["total"]
dom=lambda d:d-timedelta((d.weekday()+1)%7)
d0=dom(dias[0][0]);cel=[((dom(d)-d0).days//7,(d.weekday()+1)%7,n) for d,n in dias];W=max(c[0] for c in cel)+1
T=15.0;s=Svg(860,404,T)
ax,ay,bx,by=13.9*53/W,-2.1*53/W,5.2,8.2;OX,OY=46,312
P=lambda w,d,h=0:(OX+w*ax+d*bx,OY+w*ay+d*by-h)
pts=lambda ps:" ".join("%.1f,%.1f"%p for p in ps)
ALT=[0,20,46,72,100];TOPO=[0,"#B99C62","#DDBB7A","#F0D092","#FFEFCB"];FRENTE=[0,"#8A7142","#AE8E52","#C9A566","#E8C98C"];LADO=[0,"#5F4E2E","#7B6338","#8F7345","#B0925A"]
s.add(f'<rect width="860" height="404" rx="18" fill="{PLACA}"/>')
for x,y in((20,20),(840,20),(20,384),(840,384)):s.add(f'<circle cx="{x}" cy="{y}" r="7" fill="#b9c4be"/><path d="M{x-4.5} {y-2}L{x+4.5} {y+2}" stroke="#0c2620" stroke-width="2"/>')
s.add(s.texto("Contribuições no último ano",46,62,30,"Bold"))
# base e casas vazias
g=.4;s.add(f'<polygon points="{pts([P(-g,-g),P(W+g,-g),P(W+g,7+g),P(-g,7+g)])}" fill="#0c2620"/>')
k=.1;q=lambda w,d,h=0:[P(w+k,d+k,h),P(w+1-k,d+k,h),P(w+1-k,d+1-k,h),P(w+k,d+1-k,h)]
s.add('<path fill="#1d5245" d="'+"".join("M"+"L".join("%.1f %.1f"%p for p in q(w,d))+"Z" for w,d,n in cel)+'"/>')
t0,passo=.8,4.6/W;tw=lambda w:t0+(w+.5)*passo
# coluna que acende quando a luz passa
for w in range(W):
    t=tw(w);c=s.kf([(0,"opacity:0"),(t-.08,"opacity:0"),(t,"opacity:.5"),(t+.5,"opacity:0"),(T,"opacity:0")],ease="linear")
    s.add(f'<polygon class="{c}" opacity="0" points="{pts([P(w+k,k),P(w+1-k,k),P(w+1-k,7-k),P(w+k,7-k)])}" fill="{AMBAR}"/>')
MES="jan fev mar abr mai jun jul ago set out nov dez".split();ult=None;posm=-9
for w in range(W):
    m=(d0+timedelta(w*7+6)).month
    prox=(d0+timedelta(min(w+2,W-1)*7+6)).month
    if m!=ult and w-posm>2 and w<W-1 and(w or m==prox):
        x,y=P(w,7.9);s.add(f'<g transform="rotate(-8.6 {x:.1f} {y+12:.1f})">{s.texto(MES[m-1],x,y+12,18,"Medium",FRACO)}</g>');posm=w
    ult=m
# barras, de trás para a frente: sobem com a passagem da luz, ondulam uma vez e descem
def faces(w,d,h):
    t,b=q(w,d,h),q(w,d,0);return pts(t),pts([t[3],t[2],b[2],b[3]]),pts([t[0],t[3],b[3],b[0]])
for w,d,n in sorted((c for c in cel if c[2]),key=lambda c:c[0]*ay+c[1]*by):
    H=ALT[n];a=tw(w)+d*.03;o=7.6+(W-w)*.035+d*.03;f=T-1.5+w*.008
    ks=[(0,0),(a,0),(a+.22,1.18),(a+.36,.93),(a+.5,1),(o,1),(o+.22,1.35),(o+.42,.86),(o+.6,1.05),(o+.75,1),(f,1),(f+.35,0),(T,0)]
    F=[faces(w,d,H*v+.6) for _,v in ks];tm=[x/T for x,_ in ks];fim=faces(w,d,H)
    for i,cor in((2,LADO[n]),(1,FRENTE[n]),(0,TOPO[n])):s.add(f'<polygon points="{fim[i]}" fill="{cor}">{s.smil("points",[x[i] for x in F],times=tm)}</polygon>')
# cortina de luz que percorre o ano
c=s.kf([(0,"opacity:0;transform:none"),(t0-.2,"opacity:0;transform:none"),(t0,"opacity:1;transform:none"),(t0+W*passo,f"opacity:1;transform:translate({W*ax:.1f}px,{W*ay:.1f}px)"),(t0+W*passo+.3,f"opacity:0;transform:translate({W*ax:.1f}px,{W*ay:.1f}px)"),(T,"opacity:0;transform:none")],ease="linear")
s.add(f'<defs><linearGradient id="luz" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{AMBAR}" stop-opacity=".75"/><stop offset="1" stop-color="{AMBAR}" stop-opacity="0"/></linearGradient></defs><polygon class="{c}" opacity="0" points="{pts([P(0,-g),P(0,7+g),P(0,7+g,120),P(0,-g,120)])}" fill="url(#luz)"/>')
# contador mecânico
n=str(total);cw,ch=38,56;x0=814-cw*len(n);y0=30
s.add(f'<rect x="{x0-7}" y="{y0-7}" width="{cw*len(n)+14}" height="{ch+14}" rx="9" fill="#0c2620"/><defs><clipPath id="roda"><rect x="{x0}" y="{y0}" width="{cw*len(n)}" height="{ch}"/></clipPath><linearGradient id="curva" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04110d" stop-opacity=".9"/><stop offset=".3" stop-color="#04110d" stop-opacity="0"/><stop offset=".7" stop-color="#04110d" stop-opacity="0"/><stop offset="1" stop-color="#04110d" stop-opacity=".9"/></linearGradient></defs><g clip-path="url(#roda)">')
for i,dg in enumerate(n):
    passos=int(dg)+10*i;x=x0+i*cw;dy=-passos*ch;R="transform:none";Fm=f"transform:translateY({dy}px)"
    c=s.kf([(0,R),(t0,R),(t0+4.6+i*.25,Fm),(T-1.4,Fm),(T-.5,R),(T,R)],ease="cubic-bezier(.35,0,.25,1)")
    s.add(f'<rect x="{x+1}" y="{y0}" width="{cw-2}" height="{ch}" rx="3" fill="#F2EFE4"/><g class="{c}" transform="translate(0 {dy})">'+"".join(s.texto(str(j%10),x+cw/2,y0+42+j*ch,42,"Bold","#12302a","middle") for j in range(passos+1))+"</g>")
s.add(f'<rect x="{x0}" y="{y0}" width="{cw*len(n)}" height="{ch}" fill="url(#curva)"/></g>')
s.salvar(AQUI.parent/"assets"/"contribuicoes.svg","Contribuições no GitHub",f"{total} contribuições no último ano, em barras 3D por dia.")
