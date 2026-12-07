const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/frame.html?k=1');let i=0;for(const [n,t,o] of JSON.parse(process.argv[2])){await p.evaluate(([n,t,o])=>draw(n,t,o),[n,t,o]);
require('fs').writeFileSync(__dirname+'/../out/s'+(i++)+'.jpg',Buffer.from((await p.evaluate(()=>document.getElementById('cv').toDataURL('image/jpeg',.9))).split(',')[1],'base64'))}await b.close()})();
