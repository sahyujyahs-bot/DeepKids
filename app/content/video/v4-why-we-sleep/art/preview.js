// node preview.js T1 T2 ... -> out/pv_T.png (k=1) using voice envelopes
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const env=JSON.parse(fs.readFileSync(__dirname+'/../voice/env.json'));const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/frame.html?k=1');
for(const T of process.argv.slice(2)){await p.evaluate(([T,env])=>frame(+T,env),[T,env]);const d=await p.evaluate(()=>document.getElementById('cv').toDataURL('image/jpeg',.9));
fs.writeFileSync(__dirname+'/../out/pv_'+T+'.jpg',Buffer.from(d.split(',')[1],'base64'))}await b.close()})();
