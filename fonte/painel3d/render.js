const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const a=Object.fromEntries(process.argv.slice(2).map(x=>x.split('=')));
const types={'.js':'text/javascript','.html':'text/html','.ttf':'font/ttf','.mjs':'text/javascript'};
const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream'});r.end(d)})});
srv.listen(0,'127.0.0.1',async()=>{const port=srv.address().port;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage();p.on('console',m=>{if(!/GPU stall|GL Driver/.test(m.text()))console.log('>',m.text())});p.on('pageerror',e=>(console.log('ERR',e.stack),process.exit(1)));
await p.goto(`http://127.0.0.1:${port}/scene.html?w=${a.w||1280}&ss=${a.ss||1.5}`);await p.waitForFunction('window.ready',null,{timeout:25000});
const info=await p.evaluate('INFO');console.log(JSON.stringify(info));fs.mkdirSync(a.out,{recursive:true});
const ts=a.t?a.t.split(',').map(Number):null,from=+(a.from||0),to=+(a.to||info.DUR*info.FPS);const t0=Date.now();
const save=async n=>fs.writeFileSync(path.join(a.out,n),Buffer.from((await p.evaluate('grab()')).split(',')[1],'base64'));
if(ts)for(const t of ts){await p.evaluate(t=>renderAt(t),t);await save(`t${t}.jpg`)}
else for(let i=from;i<to;i++){await p.evaluate(t=>renderAt(t),i/info.FPS);await save(`f${String(i).padStart(4,'0')}.jpg`)}
console.log('s',(Date.now()-t0)/1000);await b.close();srv.close()});
