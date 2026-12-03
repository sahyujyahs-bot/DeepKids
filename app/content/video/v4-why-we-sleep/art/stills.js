const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log('C',m.text()));
await p.goto('file://'+__dirname+'/frame.html?k=1');
const list=JSON.parse(process.argv[2]);
for(const [n,t] of list){await p.evaluate(([n,t])=>draw(n,t),[n,t]);
 const d=await p.evaluate(()=>document.getElementById('cv').toDataURL('image/png'));
 require('fs').writeFileSync(__dirname+'/../out/'+n+'.png',Buffer.from(d.split(',')[1],'base64'));console.log(n)}
await b.close()})();
