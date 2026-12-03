// node render.js out.mp4 [from] [to]: frames at 24 fps, 1080x1920, piped into ffmpeg (no frames on disk)
const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{const out=process.argv[2],a=+(process.argv[3]||0),z=+(process.argv[4]||90);const env=JSON.parse(fs.readFileSync(__dirname+'/../voice/env.json'));
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-i','-','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/frame.html?k=2');
for(let f=Math.round(a*24);f<Math.round(z*24);f++){const d=await p.evaluate(async([T,env])=>{await frame(T,env);return document.getElementById('cv').toDataURL('image/jpeg',.93)},[f/24,env]);
 const buf=Buffer.from(d.split(',')[1],'base64');if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(f%240==0)console.log('t',f/24)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done')})();
