// node render.js tl.json out.mp4 from to  (24 fps, 1080x1920, frames piped to ffmpeg)
const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{const TL=JSON.parse(fs.readFileSync(process.argv[2])),out=process.argv[3],a=+process.argv[4],z=Math.min(+process.argv[5],TL.END),still=process.argv[6];
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/frame.html?k='+(still?1:2));
const grab=async T=>Buffer.from((await p.evaluate(async([T,TL])=>{await frame(T,TL);return document.getElementById('cv').toDataURL('image/jpeg',.93)},[T,TL])).split(',')[1],'base64');
if(still){fs.writeFileSync(out,await grab(a));await b.close();return}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-i','-','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
for(let f=Math.round(a*24);f<Math.round(z*24);f++){if(!ff.stdin.write(await grab(f/24)))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done')})();
