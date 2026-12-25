// Trying the app without signing in, then signing in: the family and its work come along. When the account already has a family,
// the work is added to it, and its child, track and levels stay.   python3 web/build_web.py && node web/tests/test_guest.js
const { chromium } = require('playwright'); const http=require('http'),fs=require('fs'),path=require('path');
const PUB=path.join(__dirname,'..','public'),FAKE=fs.readFileSync(path.join(__dirname,'fake_supabase.js'),'utf8');let bad=0;const check=(n,v,m)=>{if(!v)bad++;console.log(`guest ${n}: ${v?'ok':'FAIL '+JSON.stringify(m)}`)};
const sv=http.createServer((q,s)=>{let p=q.url.split('?')[0];if(p==='/')p='/index.html';const f=path.join(PUB,p);if(!fs.existsSync(f)){s.writeHead(404);return s.end()}s.writeHead(200,{'content-type':p.endsWith('.js')?'text/javascript':'text/html'});fs.createReadStream(f).pipe(s)});
const U='11111111-2222-3333-4444-555555555555',ME=`data/users/${U}/acct_g${U}`;
(async()=>{await new Promise(r=>sv.listen(8792,r));const b=await chromium.launch();
 for(const has of [false,true]){const c=await b.newContext(),p=await c.newPage();await c.route(u=>u.hostname!=='localhost',r=>r.abort());
  const own={setup:true,child:'Mira',age:9,board:'ncert',boards:['ncert'],subjects:['math','sci'],levels:{math:4,sci:4},updatedAt:Date.now()-9e8,log:[{date:'2026-10-20',key:'x',kind:'lesson',title:'Seeds'}],todos:[{id:'t0',title:'old'}],fx:{done:{u1:{a:1}}}};
  const guest={setup:true,child:'Asha',age:7,board:'combined',subjects:['sci'],levels:{sci:2},updatedAt:Date.now()-1e6,log:[{date:'2026-12-24',key:'y',kind:'lesson',title:'Rain'}],todos:[{id:'t1',title:'new'}],fx:{done:{u2:{b:1}}}};
  await c.addInitScript(([a,g])=>{if(!localStorage.getItem('fake-sb')){localStorage.setItem('fake-sb',a);localStorage.setItem('dk-state-guest',g)}},[JSON.stringify({docs:has?{[ME]:{path:ME,owner:U,data:own,updated_at:'2026-12-01T00:00:00Z'}}:{},shared:{},files:{}}),JSON.stringify(guest)]);
  await c.addInitScript(FAKE);await p.goto('http://localhost:8792/');await p.waitForTimeout(3000);
  const r=await p.evaluate(()=>({who:[S.child,S.age,S.board,S.levels.sci],work:[...S.log.map(l=>l.key),...S.todos.map(t=>t.id),...Object.keys(S.fx.done)].sort()})),saved=await p.evaluate(m=>JSON.parse(localStorage.getItem('fake-sb')).docs[m].data.child,ME);
  if(has){check('the family of the account stays',r.who.join()==='Mira,9,ncert,4'&&saved==='Mira',r);check('and the try-out work is added',r.work.join()==='t0,t1,u1,u2,x,y',r)}
  else check('a new account takes the whole try-out',r.who.join()==='Asha,7,combined,2'&&r.work.join()==='t1,u2,y'&&saved==='Asha',r);
  await c.close()}
 await b.close();sv.close();process.exit(bad?1:0)})()
