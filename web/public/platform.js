/* DeepKids web platform layer.
   The app was built against claude.ai's artifact runtime (window.claude.use("db"|"user"|"sample"|"assets"|"downloads")).
   This file signs the parent in with Google through Supabase, then provides the same calls backed by
   Supabase (database, storage, an edge function that calls Claude), and finally loads the app. */
(function(){
  "use strict";
  const C=window.DK_CONFIG||{},T=window.DK_TEST||null;
  const $=s=>document.querySelector(s);
  const ready=!!(C.supabaseUrl&&C.supabaseAnonKey)||!!T;
  let sb=null,session=null,uid=null,GUEST=false,VISITOR=false,plus={until:null,trial:null,credits:0,tutorCredits:0,prices:[],packs:[],tutorPacks:[],payments:false,subscription:null,history:[],loaded:false};
  /* config ai: false = Claude off; "plus" = only families with DeepKids Plus; true = every signed-in family */
  const AI=T?(T.ai??true):C.ai;
  /* AI works while the family has credits; the app (everything but AI) works in the free week and while membership is paid */
  const plusOn=()=>plus.credits>0;
  /* trying the app without signing in lasts GUEST_DAYS, counted from the first visit in this browser, a visit by a link too; then Google sign-in starts the free week */
  const GUEST_DAYS=3;
  const guestSince=()=>{try{let t=+localStorage.getItem("dk-guest-since");if(!t){t=Date.now();localStorage.setItem("dk-guest-since",String(t))}return t}catch(e){return Date.now()}};
  const guestLeft=()=>Math.max(0,Math.ceil((guestSince()+GUEST_DAYS*864e5-Date.now())/864e5));
  const guestOver=()=>{try{const t=+localStorage.getItem("dk-guest-since");return !!t&&Date.now()-t>GUEST_DAYS*864e5}catch(e){return false}};
  const memberOn=()=>{const n=new Date();return (!!plus.until&&new Date(plus.until)>n)||(!!plus.trial&&new Date(plus.trial)>n)};

  /* ---------- sign-in screen ---------- */
  const css=`.dkg{min-height:100vh;min-height:100dvh;display:grid;place-items:center;padding:24px 18px;background:#FFF6EC;font-family:system-ui,sans-serif;color:#2B2340}
   .dkg .box{max-width:400px;width:100%;display:grid;gap:16px;text-align:center}.dkg p{margin:0;line-height:1.5;color:#5d5670}
   .dkg h1{font-size:28px;margin:0}.dkg .lead{font-size:clamp(11px,calc((100vw - 36px)/22.5),19px);white-space:nowrap;font-weight:600;color:#2B2340;margin-top:-8px}.dkg .who{font-size:14.5px;margin-top:-10px}
   .dkg button{display:flex;gap:10px;align-items:center;justify-content:center;width:100%;padding:14px 18px;border-radius:16px;border:2px solid rgba(43,35,64,.15);background:#fff;font:600 17px system-ui,sans-serif;cursor:pointer;color:#2B2340}
   .dkg .dkguest{border:0;background:none;color:#5d5670;font:600 15px system-ui,sans-serif;text-decoration:underline;padding:6px;margin-top:-6px}.dkg button:active{transform:scale(.98)}.dkg .err{color:#b03a2e;font-size:14px}.dkg small{color:#776f8a;font-size:12.5px;line-height:1.5}
   .dkg .swipe{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin:0 -18px;padding:0 18px}.dkg .swipe::-webkit-scrollbar{display:none}
   .dkg .slide{flex:0 0 100%;scroll-snap-align:center;display:grid;gap:12px;align-content:start}
   .dkg .slide img{width:100%;height:auto;border-radius:24px;background:#e9dcc8;display:block}
   .dkg .slide{text-align:left}.dkg .pts{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:10px 4px 0;border-top:1px solid rgba(43,35,64,.12);font-size:13px;line-height:1.4;color:#5d5670}.dkg .pts i{display:block;font:700 10.5px system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;font-style:normal;color:#c8372d;margin-bottom:2px}.dkg .tag{justify-self:start;font-size:12px;font-weight:600;padding:3px 10px;border-radius:999px;background:#dff0ee;color:#1b6b64}
   .dkg .slide p{font-size:15px;padding:0 4px}.dkg .slide b{display:block;font-size:17px;margin-bottom:4px;color:#2B2340}
   .dkg .dots{display:flex;align-items:center;gap:7px;justify-content:center;margin-top:-4px}.dkg .dots i{width:7px;height:7px;border-radius:50%;background:rgba(43,35,64,.2)}.dkg .dots i.on{background:#2B2340;width:20px;border-radius:4px}
   .dkg .pic{position:relative;overflow:hidden;border-radius:24px;background:#e9dcc8;line-height:0}.dkg .pic>img{border-radius:0;width:100%;height:auto;display:block}
   .dkg .iamstage{container-type:size;position:relative;aspect-ratio:1200/780;background:linear-gradient(#f9ebdb,#fbf1e6);overflow:hidden}.dkg .iamstage::before{content:"";position:absolute;left:50%;top:50%;width:55%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:#ffe2a8}.dkg .iamfig{position:absolute;left:50%;bottom:3%;height:92cqh;width:calc(92cqh*343/404);transform:translateX(-50%);transform-origin:50% 100%;animation:dkbreathe 4.5s ease-in-out infinite}.dkg .iamfig img{position:absolute;background:none;border-radius:0;display:block}.dkg .iamfig .iamf{inset:0;width:100%;height:100%;opacity:0}.dkg .iamfig .iamf.on{opacity:1}.dkg .iamfig .iamblink{left:40.46%;top:12.24%;width:18.68%;height:auto;opacity:0;animation:dkblink 5s steps(1) infinite}@keyframes dkbreathe{50%{transform:translateX(-50%) scale(1.012,1.018)}}@keyframes dkblink{0%,95%{opacity:0}96%{opacity:1}}
   .dkg .p-intro-eye>img{animation:dkdeep 11s ease-in-out infinite alternate;transform-origin:50% 47%}
   .dkg .eyeglow{position:absolute;left:50%;top:47%;width:30%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:conic-gradient(rgba(255,238,160,0),rgba(255,238,160,.7) 10%,rgba(255,238,160,0) 22%,rgba(255,238,160,0) 50%,rgba(255,238,160,.6) 60%,rgba(255,238,160,0) 72%);-webkit-mask:radial-gradient(circle,#000 35%,transparent 70%);mask:radial-gradient(circle,#000 35%,transparent 70%);mix-blend-mode:screen;animation:dkspin 7s linear infinite}
   .dkg .eyering{position:absolute;left:50%;top:47%;width:26%;aspect-ratio:1;border-radius:50%;border:3px solid rgba(255,220,120,.9);transform:translate(-50%,-50%) scale(.3);opacity:0;animation:dkring 3.6s ease-out infinite}.dkg .eyering.r2{animation-delay:1.8s}
   .dkg .p-intro-mirror>img{animation:dksway 4.8s ease-in-out infinite;transform-origin:50% 85%}
   .dkg .bfly{position:absolute;width:9%;height:auto;opacity:.95;animation:dkfloat 7s ease-in-out infinite}.dkg .bfly .wing{transform-origin:50% 50%;transform-box:fill-box;animation:dkflap .45s ease-in-out infinite alternate}.dkg .bfly.b1{left:12%;top:58%}.dkg .bfly.b2{left:78%;top:22%;animation-delay:-2.5s}.dkg .bfly.b3{left:62%;top:70%;animation-delay:-4.5s;width:7%}
   .dkg .p-intro-track>img{animation:dkfly 3.8s ease-in-out infinite}
   .dkg .spark{position:absolute;bottom:6%;font-style:normal;font-size:20px;line-height:1;color:#ffd166;opacity:0;animation:dkrise 4.4s ease-out infinite}.dkg .spark.s1{left:22%}.dkg .spark.s2{left:38%;animation-delay:.9s;font-size:14px}.dkg .spark.s3{left:55%;animation-delay:1.8s}.dkg .spark.s4{left:70%;animation-delay:2.7s;font-size:16px}.dkg .spark.s5{left:84%;animation-delay:3.5s;font-size:12px}
   .dkg .p-intro-calm>img{animation:dkdeep 16s ease-in-out infinite alternate;transform-origin:62% 26%}
   .dkg .moonglow{position:absolute;left:62%;top:26%;width:46%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(255,243,196,.6),rgba(255,243,196,0) 66%);animation:dkpulse 4s ease-in-out infinite alternate}
   .dkg .star{position:absolute;width:3px;height:3px;border-radius:50%;background:#fff;animation:dktwinkle 2.4s ease-in-out infinite}.dkg .star.t1{left:12%;top:10%}.dkg .star.t2{left:30%;top:22%;animation-delay:.6s}.dkg .star.t3{left:84%;top:12%;animation-delay:1.1s}.dkg .star.t4{left:92%;top:34%;animation-delay:1.6s}.dkg .star.t5{left:44%;top:6%;animation-delay:.3s}.dkg .star.t6{left:20%;top:36%;animation-delay:1.9s}
   .dkg .shoot{position:absolute;left:8%;top:8%;width:18%;height:2px;background:linear-gradient(90deg,rgba(255,255,255,0),#fff);transform:rotate(28deg);opacity:0;animation:dkshoot 9s ease-in infinite 3s}
   @keyframes dkdeep{to{transform:scale(1.16)}}@keyframes dkspin{to{transform:translate(-50%,-50%) rotate(360deg)}}@keyframes dkring{0%{transform:translate(-50%,-50%) scale(.3);opacity:.9}100%{transform:translate(-50%,-50%) scale(1.5);opacity:0}}
   @keyframes dksway{0%,100%{transform:rotate(-2.4deg) translateY(0)}50%{transform:rotate(2.4deg) translateY(-5px)}}@keyframes dkflap{to{transform:scaleX(.3)}}@keyframes dkfloat{0%,100%{transform:translate(0,0) rotate(-6deg)}33%{transform:translate(28px,-22px) rotate(8deg)}66%{transform:translate(-20px,-34px) rotate(-4deg)}}
   @keyframes dkfly{0%,100%{transform:translateY(5px) rotate(.8deg)}50%{transform:translateY(-9px) rotate(-1.8deg)}}@keyframes dkrise{0%{transform:translateY(0) scale(.6);opacity:0}15%{opacity:1}100%{transform:translateY(-210px) scale(1.1);opacity:0}}
   @keyframes dkpulse{from{transform:translate(-50%,-50%) scale(.9);opacity:.55}to{transform:translate(-50%,-50%) scale(1.14);opacity:1}}@keyframes dktwinkle{0%,100%{opacity:.15;transform:scale(.7)}50%{opacity:1;transform:scale(1.5)}}@keyframes dkshoot{0%{opacity:0;transform:translate(0,0) rotate(28deg)}3%{opacity:1}12%{opacity:0;transform:translate(160px,85px) rotate(28deg)}100%{opacity:0}}
   @media(prefers-reduced-motion:reduce){.dkg .pic *,.dkg .pic>img{animation:none!important}}
   .dkg .intro,.dkg .show{display:grid;gap:16px}.dkg .gbtn{display:flex;justify-content:center}
   @media(max-width:899px){.dkg{min-height:100dvh;padding:10px 18px 12px}.dkg .box{gap:8px}.dkg h1{font-size:clamp(22px,3.6dvh,28px)}.dkg .pic{height:clamp(110px,26dvh,300px)}.dkg .pic>img{height:100%;object-fit:cover}.dkg .iamstage{height:100%;aspect-ratio:auto}.dkg .slide{gap:6px}.dkg .slide p{font-size:clamp(12.5px,1.9dvh,15px)}.dkg .slide b{font-size:clamp(14px,2.2dvh,17px);margin-bottom:2px}.dkg .pts{font-size:clamp(11.5px,1.7dvh,13px);gap:8px;padding-top:6px}.dkg small{font-size:11.5px}}@media(max-width:899px) and (max-height:620px){.dkg small,.dkg .tag{display:none}}@media(max-width:899px){.dkg .intro,.dkg .show{display:contents}.dkg h1,.dkg .lead,.dkg .who{order:1}.dkg .show>*{order:2}.dkg .dkgo,.dkg .dkguest,.dkg .err,.dkg small{order:3}}@media(max-width:899px) and (max-height:480px){.dkg .dkgo,.dkg .dkguest,.dkg .err{order:1}}
   @media(min-width:900px){.dkg{padding:40px 5vw}.dkg .box{max-width:1800px;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);column-gap:6vw;align-items:center;text-align:left}.dkg h1{font-size:clamp(44px,4.4vw,72px);line-height:1.1}.dkg .lead{font-size:clamp(13px,1.5vw,28px);margin-top:0}.dkg .who{font-size:clamp(16px,1.3vw,20px);margin-top:0}.dkg .show{gap:12px}.dkg .swipe{margin:0;padding:0}}`;
  /* what DeepKids does: one picture and its words per slide, swiped by hand */
  // the welcome slides before log-in: one list in app/content/welcome.json, which the app uses too.
  // [picture, heading, one line, two points, optional tag]
  const slides=()=>fetch("/welcome.json").then(r=>r.json()).catch(()=>[]);
  const GOOGLE=`<svg width="20" height="20" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.6 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.9 1.2 8 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.6 15.1 18.9 12 24 12c3.1 0 5.9 1.2 8 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>Continue with Google`;
  /* each picture moves in its own way, from the meaning of the picture: diving into the eye, a butterfly costume that flutters, a girl lifted into the air, the Moon glowing over the roof */
  const BFLY=(c,i)=>`<svg class="bfly b${i}" viewBox="0 0 24 20" aria-hidden="true"><g class="wing"><path d="M12 10C8 1 1 2 2 8c1 4 6 4 10 2zM12 10c-4 8-9 8-9 3 0-3 5-5 9-3z" fill="${c}"/><path d="M12 10C16 1 23 2 22 8c-1 4-6 4-10 2zM12 10c4 8 9 8 9 3 0-3-5-5-9-3z" fill="${c}"/></g><path d="M12 5v10" stroke="#3a2a2a" stroke-width="1.2"/></svg>`;
  const MOVE={
    "intro-eye":`<i class="eyering"></i><i class="eyering r2"></i><i class="eyeglow"></i>`,
    "intro-mirror":BFLY("#f4b942",1)+BFLY("#5aa9e6",2)+BFLY("#e5738a",3),
    "intro-track":`<i class="spark s1">✦</i><i class="spark s2">✦</i><i class="spark s3">✦</i><i class="spark s4">✦</i><i class="spark s5">✦</i>`,
    "intro-calm":`<i class="moonglow"></i><i class="star t1"></i><i class="star t2"></i><i class="star t3"></i><i class="star t4"></i><i class="star t5"></i><i class="star t6"></i><i class="shoot"></i>`
  };
  /* IAm looks straight at the viewer, then glances up, reads and turns a page, and looks back */
  const IAMSEQ=[["",3000],["glance",1000],["",2000],["read",1800]];
  function iamLife(){const fr=[...document.querySelectorAll(".iamfig .iamf")];if(!fr.length)return;let k=0;(function step(){if(!document.body.contains(fr[0]))return;const [f,ms]=IAMSEQ[k++%IAMSEQ.length];fr.forEach(x=>x.classList.toggle("on",(x.dataset.f||"")===f));setTimeout(step,ms)})()}
  async function signInScreen(msg){
    const FEATS=await slides();
    document.body.innerHTML=`<style>${css}</style><div class="dkg"><div class="box"><div class="intro"><h1>DeepKids Gurukul</h1><p class="lead">The only app homeschooling parents need.</p><p class="who">For Indian families with children aged 6 to 10.</p>
      ${ready?`<button id="dkGoogle" class="dkgo">${GOOGLE}</button>`:`<p class="err">This site isn't connected to its database yet. Fill in web/public/config.js (see web/SETUP.md).</p>`}
      ${guestOver()?"":`<button id="dkGuest" class="dkguest">Continue without signing in</button>`}
      ${msg?`<p class="err">${msg}</p>`:cameByLink()?`<p class="lead">Sign in to carry on. What you were reading opens again.</p>`:""}
      <small>We use your Google account only to sign you in. Your family's plans, progress and photos are private to you. Without signing in, your plan stays on this device only. By continuing you agree to the <a href="/terms" target="_blank" rel="noopener">Terms</a> and the <a href="/privacy" target="_blank" rel="noopener">Privacy page</a>.</small></div>
      <div class="show"><div class="swipe">${FEATS.map(([n,t,d,pts,tag],i)=>`<div class="slide"><div class="pic p-${n}">${n==="intro-iam"?`<div class="iamstage"><span class="iamfig"><img class="iamf on" src="/media/ui/iam.webp" alt=""><img class="iamf" data-f="glance" src="/media/ui/iam-glance.webp" alt=""><img class="iamf" data-f="read" src="/media/ui/iam-read.webp" alt=""><img class="iamblink" src="/media/ui/iam-blink.webp" alt=""></span></div>`:`<img src="/media/ui/${n}.jpg" alt="" ${i?'loading="lazy"':'fetchpriority="high"'}>`}${MOVE[n]||""}</div><div><b>${t}</b><p>${d}</p></div><div class="pts">${pts.map(([l,x])=>`<div><i>${l}</i>${x}</div>`).join("")}</div>${tag?`<span class="tag">${tag}</span>`:""}</div>`).join("")}</div>
      <div class="dots">${FEATS.map((f,i)=>`<i${i?"":' class="on"'}></i>`).join("")}</div></div></div></div>`;
    iamLife();
    const sw=$(".swipe");sw.onscroll=()=>{const k=Math.round(sw.scrollLeft/sw.clientWidth);document.querySelectorAll(".dots i").forEach((d,i)=>d.classList.toggle("on",i===k))};
    document.querySelectorAll(".dkgo").forEach(x=>x.onclick=async()=>{x.disabled=true;try{await showWait("Taking you to Google…");try{sessionStorage.setItem("dk-signin","1")}catch(e){}await sb.auth.signInWithOAuth({provider:"google",options:{redirectTo:location.origin+location.pathname}})}catch(e){signInScreen("Couldn't start Google sign-in. Try again.")}});
    const gb=$("#dkGuest");if(gb)gb.onclick=()=>{try{localStorage.setItem("dk-guest","1");guestSince();sessionStorage.setItem("dk-gs","1")}catch(e){}location.reload()};
    const b=$("#dkGoogle");
    // Google's own button signs in through a pop-up, which comes back blank on phones (most of all from the home-screen
    // app), so phones use the plain button: the whole page goes to Google and comes back signed in
    // Phones in the browser use Google's own button too, so Google shows "DeepKids" and not the database's address
    if(b)googleButton(b)}
  /* With our own Google client id, Google signs in on this page, so Google shows "DeepKids" instead of the database's address: with its
     own button on the sign-in page, and with its one-tap card there and over a lesson opened by a link. Without the id (or if Google's
     script can't load) the plain button above is used, and on iPhones and in the installed app. */
  const plainGoogle=/iPhone|iPad|iPod/i.test(navigator.userAgent)||matchMedia("(display-mode: standalone)").matches;
  async function googleHere(failed){if(!C.googleClientId||plainGoogle)return null;
    try{await load("https://accounts.google.com/gsi/client");const g=window.google?.accounts?.id;if(!g)return null;
      const raw=btoa(String.fromCharCode(...crypto.getRandomValues(new Uint8Array(16))));
      // Google puts a nonce in the sign-in token (always, for its one-tap prompt), and the database insists on being given it: Google gets the hash, the database the original
      const h=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(raw)),hex=[...new Uint8Array(h)].map(x=>x.toString(16).padStart(2,"0")).join("");
      g.initialize({client_id:C.googleClientId,ux_mode:"popup",nonce:hex,callback:async r=>{showWait("Signing you in…");try{sessionStorage.setItem("dk-signin","1")}catch(e){}const {error}=await sb.auth.signInWithIdToken({provider:"google",token:r.credential,nonce:raw});if(error)return failed();location.reload()}});
      // Google offers the account already on this phone in one tap, instead of the long list of every account
      g.prompt();return g}catch(e){return null}}
  async function googleButton(b){const g=await googleHere(()=>signInScreen("Couldn't sign in with Google. Try again."));if(!g)return;
    const d=document.createElement("div");d.className="dkgo gbtn";b.replaceWith(d);g.renderButton(d,{theme:"outline",size:"large",shape:"pill",text:"continue_with",width:Math.max(200,Math.min(320,innerWidth-40))})}

  /* ---------- helpers ---------- */
  const err=(code,message)=>Object.assign(new Error(message||code),{code});
  let saving=Promise.resolve();
  // after Google's calendar consent screen, the long-lasting key goes to the gcal function once; the browser never keeps it
  async function keepG(s){try{if(s?.provider_refresh_token&&localStorage.getItem("dk-gcal")==="1"){await fetch(C.supabaseUrl+"/functions/v1/gcal",{method:"POST",headers:{"content-type":"application/json",authorization:"Bearer "+s.access_token,apikey:C.supabaseAnonKey||""},body:JSON.stringify({action:"save",refresh_token:s.provider_refresh_token})});localStorage.setItem("dk-gcal","done")}}catch(e){}}
  async function token(){if(T)return "test-token";if(!navigator.onLine)return "";const {data}=await sb.auth.getSession();return data?.session?.access_token||""}
  function toB64(blob){return new Promise((res,rej)=>{const r=new FileReader();r.onload=()=>res(String(r.result).split(",")[1]);r.onerror=rej;r.readAsDataURL(blob)})}
  async function shrink(blob,max,q){try{if(!blob.type||!blob.type.startsWith("image/")||blob.type==="image/gif"||blob.type==="image/svg+xml")return blob;const b=await createImageBitmap(blob),s=Math.min(1,max/Math.max(b.width,b.height));if(s===1&&blob.size<400*1024)return blob;const c=document.createElement("canvas");c.width=Math.round(b.width*s);c.height=Math.round(b.height*s);const g=c.getContext("2d");g.fillStyle="#fff";g.fillRect(0,0,c.width,c.height);g.drawImage(b,0,0,c.width,c.height);const out=await new Promise(r=>c.toBlob(r,"image/jpeg",q));return out&&out.size<blob.size?out:blob}catch(e){return blob}}
  async function fn(name,body){let r;try{r=await fetch((name==="claude"&&C.functionsUrl)||(C.supabaseUrl+"/functions/v1/"+name),{method:"POST",headers:{"content-type":"application/json",authorization:"Bearer "+await token(),apikey:C.supabaseAnonKey||""},body:JSON.stringify(body)})}catch(e){throw err("unavailable","Couldn't reach DeepKids just now.")}
    let j=null;try{j=await r.json()}catch(e){}if(!r.ok)throw err(j?.code||"unavailable",j?.message||("HTTP "+r.status));return j}
  const snap=(row)=>({exists:!!row,data:()=>row?row.data:undefined,at:row?.updated_at||""});

  /* ---------- db: private family documents + shared topic library ---------- */
  function makeDb(){
    const docs=()=>sb.from("docs"),shared=()=>sb.from("shared");
    const isPrivate=p=>p.startsWith("data/users/");
    function doc(path){
      if(!isPrivate(path)){const [coll,...rest]=path.split("/");return sharedDoc(coll,rest.join("/"))}
      return {
        async get(){const {data,error}=await docs().select("data,updated_at").eq("path",path).maybeSingle();if(error)throw err("db_error",error.message);return snap(data)},
        /* with {at,was} it is written only if the copy there is still the one of `was` ("" = none yet), so two devices never write over each other */
        async set(obj,{at=new Date().toISOString(),was}={}){const row={path,owner:uid,data:obj,updated_at:at};let res;
          if(was===undefined)res=await docs().upsert(row);
          else if(!was)res=await docs().insert(row);
          else{res=await docs().update({data:obj,updated_at:at}).eq("path",path).eq("updated_at",was).select("path");if(!res.error&&!res.data.length)throw err("conflict")}
          if(res.error)throw err(res.error.code==="23505"?"conflict":"db_error",res.error.message)},
        async stamp(){const {data,error}=await docs().select("updated_at").eq("path",path).maybeSingle();if(error)throw err("db_error",error.message);return data?new Date(data.updated_at).toISOString():""},
        async update(obj){const cur=(await this.get()).data()||{};return this.set({...cur,...obj})},
        async delete(){const {error}=await docs().delete().eq("path",path);if(error)throw err("db_error",error.message)},
        onSnapshot(cb,onErr){let last="",stop=false;const poll=async()=>{if(stop||document.hidden)return;try{const {data,error}=await docs().select("data,updated_at").eq("path",path).maybeSingle();if(error)throw error;const v=data?.updated_at||"";if(v!==last)cb(snap(data));last=v}catch(e){onErr&&onErr(e)}};
          poll();const t=setInterval(poll,60000),vis=()=>{if(!document.hidden)poll()};document.addEventListener("visibilitychange",vis);return ()=>{stop=true;clearInterval(t);document.removeEventListener("visibilitychange",vis)}}}}
    function sharedDoc(coll,id){return {
      async get(){const {data,error}=await shared().select("id,data").eq("coll",coll).eq("id",id).maybeSingle();if(error)throw err("db_error",error.message);return snap(data)},
      async set(obj){const {error}=await shared().upsert({id,coll,data:obj});if(error)throw err("db_error",error.message)}}}
    function collection(name){
      // a person's own documents: one by id, or all of them (to find a family saved under an older log-in)
      if(isPrivate(name))return {doc:id=>doc(name+"/"+id),
        async get(){const {data,error}=await docs().select("path,data").like("path",name+"/%");if(error)throw err("db_error",error.message);return {docs:(data||[]).map(r=>({id:r.path.slice(name.length+1),data:()=>r.data})),size:(data||[]).length}}};
      const q={n:500};const api={
        limit(n){q.n=n;return api},
        async get(){const {data,error}=await shared().select("id,data").eq("coll",name).order("created_at",{ascending:false}).limit(q.n);if(error)throw err("db_error",error.message);return {docs:(data||[]).map(r=>({id:r.id,data:()=>r.data})),size:(data||[]).length}},
        doc:id=>sharedDoc(name,id),
        async add(obj){const id=crypto.randomUUID();const {error}=await shared().insert({id,coll:name,data:obj});if(error)throw err("db_error",error.message);return {id}}};
      return api}
    return Object.freeze({doc,collection})}

  /* ---------- user ---------- */
  function makeUser(){const u=session.user||{},m=u.user_metadata||{};return Object.freeze({
    id:async()=>u.id,me:async()=>({id:u.id,name:m.full_name||m.name||(u.email||"").split("@")[0],email:u.email||"",avatar:m.avatar_url||""}),
    isOwner:()=>false,canEdit:()=>false,can:()=>null,profiles:async ids=>Object.fromEntries((ids||[]).map(i=>[i,{name:""}]))})}

  /* ---------- sample: Claude through our edge function ---------- */
  /* every AI call asks first: the parent sees what is sent and that it uses their Plus AI allowance */
  const AIK="dk-ai-ok-"+new Date().toISOString().slice(0,10);
  function aiConsent(opts){try{if(localStorage.getItem(AIK)==="1")return Promise.resolve(true)}catch(e){}
    return new Promise(res=>{const n=(opts.images||[]).length,d=document.createElement("dialog");d.className="dk-ai";
      d.innerHTML=`<div class="dk-ai-box"><b>✦ This step uses DeepKids AI</b><p>${opts.purpose?String(opts.purpose).replace(/[<&]/g,""):"DeepKids will ask Claude, an AI model made by Anthropic, to help with this."} What you typed${n?` and ${n} photo${n>1?"s":""}`:""} will be sent to Claude through DeepKids. Nothing is kept by Claude for training.</p><p class="dk-ai-s">A short answer uses one AI credit; a long one, or one with photos, a few. You have ${opts.log?.kind==="tutor"?plus.tutorCredits:plus.credits} left.</p><label><input type="checkbox"> Don't ask again today on this device</label><div><button data-v="0">Not now</button><button data-v="1" class="dk-ai-go">Go ahead</button></div></div>`;
      if(!document.getElementById("dk-ai-css")){const st=document.createElement("style");st.id="dk-ai-css";st.textContent=".dk-ai{border:0;padding:0;background:transparent;max-width:calc(100vw - 32px)}.dk-ai::backdrop{background:rgba(20,15,35,.45)}.dk-ai-box{background:#fff;color:#2B2340;border-radius:20px;max-width:380px;padding:18px;font:15px/1.45 system-ui,sans-serif;box-shadow:0 10px 40px rgba(0,0,0,.25)}.dk-ai-box b{font-size:17px}.dk-ai-box p{margin:8px 0}.dk-ai-s{font-size:13px;color:#6b6380}.dk-ai-box label{font-size:13px;display:flex;gap:6px;align-items:center;margin:6px 0 12px}.dk-ai-box div{display:flex;gap:8px;justify-content:flex-end}.dk-ai-box button{border:0;border-radius:12px;padding:10px 16px;font:600 15px system-ui;background:#f1ece4;color:#2B2340}.dk-ai-box .dk-ai-go{background:#2B2340;color:#fff}.dk-ai-run{position:fixed;left:50%;bottom:90px;transform:translateX(-50%);z-index:99998;background:#2B2340;color:#fff;border-radius:999px;padding:8px 14px;font:600 13px system-ui}";document.head.appendChild(st)}
      d.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;const ok=b.dataset.v==="1";if(ok&&d.querySelector("input").checked)try{localStorage.setItem(AIK,"1")}catch(x){}d.close();d.remove();res(ok)});
      d.addEventListener("cancel",e=>{e.preventDefault();d.close();d.remove();res(false)});
      document.body.appendChild(d);try{d.showModal()}catch(e){d.setAttribute("open","")}d.querySelector(".dk-ai-go").focus()})}
  function makeSample(){
    async function call(input,opts={}){if(!opts.consented&&!await aiConsent(opts))throw err("cancelled","You chose not to use AI this time.");
      const run=document.createElement("div");run.className="dk-ai-run";run.textContent="✦ Using DeepKids AI…";document.body.appendChild(run);
      try{return await callAI(input,opts)}finally{run.remove()}}
    async function callAI(input,opts={}){const imgs=[];for(const b of (opts.images||[]).slice(0,8)){const s=await shrink(b,1568,.85);imgs.push({media_type:s.type&&s.type.startsWith("image/")?s.type:"image/jpeg",data:await toB64(s)})}
      const docs=[];for(const b of (opts.docs||[]).slice(0,2))docs.push({media_type:"application/pdf",data:await toB64(b)});
      const tutorCall=opts.log?.kind==="tutor";
      /* the child's name never leaves: nameOut in app/src/js/17-ai.js */
      const bare=v=>typeof v==="string"?window.nameOut(v):Array.isArray(v)?v.map(bare):v&&typeof v==="object"?Object.fromEntries(Object.entries(v).map(([k,x])=>[k,bare(x)])):v;
      const body={input:bare(input),context:bare(opts.context),images:imgs,docs,tier:opts.modelTier||"default",log:opts.log,json:!!opts.json,stream:!!opts.onText&&tutorCall};
      let r;try{r=await fetch(C.functionsUrl||(C.supabaseUrl+"/functions/v1/claude"),{method:"POST",headers:{"content-type":"application/json",authorization:"Bearer "+await token(),apikey:C.supabaseAnonKey||""},body:JSON.stringify(body),signal:opts.signal})}catch(e){throw err("unavailable","Couldn't reach DeepKids just now.")}
      /* a lesson reply arrives as lines while it is written: {"d":words}, then {"done":true,...} or {"error":{...}} */
      if(r.ok&&(r.headers.get("content-type")||"").includes("ndjson")){let acc="",buf="",fin=null;const rd=r.body.getReader(),dec=new TextDecoder();
        for(;;){const {value,done}=await rd.read();if(value)buf+=dec.decode(value,{stream:true});const ls=buf.split("\n");buf=done?"":ls.pop();
          for(const l of ls){if(!l.trim())continue;let o;try{o=JSON.parse(l)}catch(e){continue}
            if(o.d){acc+=o.d;try{opts.onText({text:acc,delta:o.d})}catch(e){}}else if(o.error)throw err(o.error.code||"unavailable",o.error.message);else if(o.done)fin=o}
          if(done)break}
        if(!fin)throw err("unavailable","Claude didn't answer. Try again.");
        if(typeof fin.credits==="number")plus[tutorCall?"tutorCredits":"credits"]=fin.credits;
        return {text:fin.text,truncated:fin.truncated,streamed:true}}
      let j=null;try{j=await r.json()}catch(e){}
      if(r.status===402){plus[tutorCall?"tutorCredits":"credits"]=0;if(!tutorCall)window.dispatchEvent(new Event("dk-needs-credits"))}
      if(j&&typeof j.credits==="number")plus[tutorCall?"tutorCredits":"credits"]=j.credits;
      if(!r.ok)throw err(j?.code||(r.status===429?"rate_limited":r.status===401?"not_granted":"unavailable"),j?.message||("HTTP "+r.status));
      return j}
    const sample=async(input,opts)=>{const j=await call(input,opts);if(opts?.onText&&!j.streamed)try{opts.onText({text:j.text,delta:j.text})}catch(e){}return {text:j.text||"",truncated:!!j.truncated}};
    sample.json=async(input,opts)=>{const j=await call(input,{...opts,json:true});if(j.json===undefined||j.json===null)throw err("invalid_json","No JSON in the answer");return j.json};
    sample.limits=async()=>({images:true,docs:true});
    return Object.freeze(sample)}

  /* ---------- assets: photos and files in private storage ---------- */
  function makeAssets(){const bucket=()=>sb.storage.from("uploads");return Object.freeze({
    async upload(blob){if(!blob||!blob.size)throw err("bad_request","Empty file");const s=await shrink(blob,1600,.82);if(s.size>20*1024*1024)throw err("too_large","Over 20 MB");
      const ext=(s.type==="image/jpeg"?"jpg":(blob.name&&/\.\w{2,5}$/.test(blob.name)?blob.name.split(".").pop():(s.type.split("/")[1]||"bin"))).toLowerCase().replace("jpeg","jpg");
      const id=`${uid}/${crypto.randomUUID()}.${ext}`;const {error}=await bucket().upload(id,s,{contentType:s.type||"application/octet-stream",upsert:false});if(error)throw err("upload_failed",error.message);
      return {id,url:"/_blob/"+id,sizeBytes:s.size,contentType:s.type}},
    async list(){const {data}=await bucket().list(uid,{limit:1000});return {assets:(data||[]).map(f=>({id:uid+"/"+f.name,url:"/_blob/"+uid+"/"+f.name,sizeBytes:f.metadata?.size||0,contentType:f.metadata?.mimetype||""})),usage:{}}},
    async delete(id){if(!String(id).startsWith(uid+"/"))throw err("bad_request");const {error}=await bucket().remove([id]);if(error)throw err("delete_failed",error.message)}})}

  /* ---------- showcase: a private link to chosen photos (table showcases; the page /show/ reads it through the function "showcase") ---------- */
  function makeShowcase(){const t=()=>sb.from("showcases");return Object.freeze({
    async create({title,child,items}){const token=Array.from(crypto.getRandomValues(new Uint8Array(18)),b=>"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_"[b%64]).join("");
      const own=(items||[]).filter(i=>String(i.id).startsWith(uid+"/")).slice(0,60).map(i=>({id:i.id,cap:String(i.cap||"").slice(0,140)}));if(!own.length)throw err("bad_request","No photos");
      const {error}=await t().insert({token,owner:uid,title:String(title||"").slice(0,80),child:String(child||"").slice(0,40),items:own});if(error)throw err("db_error",error.message);return {token}},
    async remove(token){const {error}=await t().delete().eq("token",token);if(error)throw err("db_error",error.message)}})}

  /* ---------- content edits: the owner rewrites any text in the app; every family sees the new text ---------- */
  /* table content_edits (k = the original text, t = the new text), writable only by emails listed in table editors */
  function makeEdits(){const t=()=>sb.from("content_edits");return Object.freeze({
    async list(){const {data,error}=await t().select("k,t");if(error)throw err("db_error",error.message);return data||[]},
    async put(k,text){const {error}=await t().upsert({k,t:text,updated_at:new Date().toISOString()});if(error)throw err("db_error",error.message)},
    async del(k){const {error}=await t().delete().eq("k",k);if(error)throw err("db_error",error.message)},
    async canEdit(){try{const e=(session?.user?.email||"").toLowerCase();if(!e)return false;const {data}=await sb.from("editors").select("email").eq("email",e).maybeSingle();return !!data}catch(x){return false}}})}

  /* ---------- topics searched with no lesson, quick lessons and full-lesson requests (edge function unit-request) ---------- */
  function makeRequest(){const post=(action,b)=>fn("unit-request",{action,...b});return Object.freeze({send:b=>post("request",b),saw:b=>post("searched",b),mini:b=>post("mini",b),async mine(){return (await post("mine",{})).requests||[]}})}

  /* ---------- what the family asked IAm: read it back, or delete it all ---------- */
  function makeChats(){return Object.freeze({async list(){const {data,error}=await sb.from("iam_chats").select("id,created_at,place,question,answer").order("created_at",{ascending:false}).limit(60);if(error)throw err("db_error",error.message);return data||[]},async clear(){const {error}=await sb.from("iam_chats").delete().eq("user_id",uid);if(error)throw err("db_error",error.message)}})}

  /* ---------- downloads ---------- */
  const downloads=Object.freeze({async save({filename,data}){const blob=data instanceof Blob?data:new Blob([data]);const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=filename||"download";document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),30000);return "saved"}});

  /* ---------- the window.claude the app expects ---------- */
  const caps={};
  /* ---------- visits: which screens a signed-in family opens, for how long, and a few things that happened (table "visits", insert only). Someone trying the app without signing in is only counted: three events, with nothing that says who ---------- */
  const visitId=Math.random().toString(36).slice(2,10)+Date.now().toString(36);
  function visit(kind,name,seconds){try{if(GUEST){if(kind==="event")Promise.resolve(sb?.from("visits").insert({visit:visitId,kind,name})).catch(()=>{});return}if(!uid)return;Promise.resolve(sb.from("visits").insert({user_id:uid,visit:visitId,kind,name:name||null,seconds:seconds??null})).catch(()=>{})}catch(e){}}

  function install(){Object.assign(caps,{db:makeDb(),user:makeUser(),sample:(AI===true||(AI&&(plusOn()||plus.tutorCredits>0)))?makeSample():null,assets:makeAssets(),showcase:makeShowcase(),request:makeRequest(),chats:makeChats(),downloads});
    window.claude=Object.freeze({use:async name=>caps[name]||null});
    window.DK_PLATFORM={name:"web",visit,edits:makeEdits(),lookup:q=>fn("lookup",{q}),websearch:q=>fn("websearch",{q}),signOut:async()=>{await sb.auth.signOut();location.reload()},user:()=>session?.user||null,gcal:async b=>{const r=await fetch(C.supabaseUrl+"/functions/v1/gcal",{method:"POST",headers:{"content-type":"application/json",authorization:"Bearer "+await token(),apikey:C.supabaseAnonKey||""},body:JSON.stringify(b)}),j=await r.json().catch(()=>({}));if(!r.ok)throw err(j.code||"unavailable","Google Calendar didn't answer.");return j},gcalLink:async()=>{try{localStorage.setItem("dk-gcal","1")}catch(e){}await sb.auth.signInWithOAuth({provider:"google",options:{redirectTo:location.origin+location.pathname,scopes:"https://www.googleapis.com/auth/calendar.events https://www.googleapis.com/auth/calendar.calendarlist.readonly",queryParams:{access_type:"offline",prompt:"consent"}}})},gcalReturned:async()=>{await saving;try{if(localStorage.getItem("dk-gcal")==="done"){localStorage.removeItem("dk-gcal");return true}}catch(e){}return false},plus:()=>({...plus,on:plusOn(),member:memberOn()}),speak:async(text,voice)=>{const r=await fetch(C.functionsUrl?C.functionsUrl.replace(/claude$/,"speak"):C.supabaseUrl+"/functions/v1/speak",{method:"POST",headers:{"content-type":"application/json",authorization:"Bearer "+await token(),apikey:C.supabaseAnonKey||""},body:JSON.stringify({text,voice})});if(r.status===402){plus.tutorCredits=0;throw err("needs_plan","IAm's voice needs credits.")}if(!r.ok)throw err(r.status===429?"rate_limited":"unavailable","The voice didn't answer.");const c=parseInt(r.headers.get("x-credits"),10);if(c>=0)plus.tutorCredits=c;return await r.blob()},usage:async()=>{const {data,error}=await sb.from("ai_ledger").select("at,kind,place,credits").gte("at",new Date(Date.now()-30*864e5).toISOString()).order("at",{ascending:false}).limit(2000);if(error)throw error;return data||[]}};
    if(plus.payments)Object.assign(window.DK_PLATFORM,{upgrade,subscribe,switchPlan,cancelSubscription,refreshPlus:plusStatus})}

  /* ---------- without signing in: the family's plan stays on this phone; no database, photos or AI ---------- */
  function installGuest(){
    // left open past the last free day: coming back to it asks them to sign in, as opening it afresh does
    document.addEventListener("visibilitychange",()=>{if(!document.hidden&&guestOver())location.reload()});
    Object.assign(caps,{db:null,user:null,sample:null,assets:null,request:null,chats:null,downloads});
    window.claude=Object.freeze({use:async name=>caps[name]||null});
    try{if(sessionStorage.getItem("dk-gs")){sessionStorage.removeItem("dk-gs");window.gtag&&gtag("event","guest_start");visit("event","guest:start")}}catch(e){}
    window.DK_PLATFORM={name:"web",guest:true,visitor:VISITOR,visit,edits:{list:async()=>[],canEdit:async()=>false},signOut:async()=>{try{localStorage.removeItem("dk-guest")}catch(e){}location.reload()},plans:()=>fetch(C.supabaseUrl+"/functions/v1/plus",{method:"POST",headers:{"content-type":"application/json",authorization:"Bearer "+(C.supabaseAnonKey||""),apikey:C.supabaseAnonKey||""},body:JSON.stringify({action:"plans"})}).then(r=>r.json()),signIn:async()=>{try{await sb.auth.signInWithOAuth({provider:"google",options:{redirectTo:location.origin+location.pathname}})}catch(e){location.reload()}},user:()=>null,plus:()=>({on:false}),guestLeft}}

  /* ---------- DeepKids Plus: status and Razorpay checkout ---------- */
  async function plusStatus(){if(!navigator.onLine)return;try{const j=await Promise.race([fn("plus",{action:"status"}),new Promise((_,rej)=>setTimeout(()=>rej(err("timeout")),6000))]);plus={until:j.valid_until||null,trial:j.trial_ends||null,credits:j.credits||0,tutorCredits:j.tutor_credits||0,prices:j.prices||[],packs:j.packs||[],tutorPacks:j.tutor_packs||[],payments:!!j.payments,subscription:j.subscription||null,history:j.history||[],loaded:true}}catch(e){console.warn("plus status",e)}}
  const inr=n=>"₹"+Number(n).toLocaleString("en-IN");
  const per=p=>p.months===1?"Monthly":p.months===12?"Yearly":p.months+" months";
  const monthly=p=>p.months>1?` <small>(${inr(Math.round(p.inr/p.months))}/month)</small>`:"";
  const packName=p=>p.credits+" AI credits",tutorPackName=p=>p.credits+" AI Tutor credits";
  /* always shown, even with one choice, so a parent sees the price before paying */
  function pick(list,title,name,extra){if(!list.length)return Promise.resolve(null);
    return new Promise(res=>{const d=document.createElement("dialog");d.className="dkpay";
      d.innerHTML=`<style>.dkpay{border:0;padding:0;margin:0;max-width:none;max-height:none;width:100%;height:100%;background:rgba(43,35,64,.45);display:grid;place-items:end center;font-family:system-ui,sans-serif}.dkpay::backdrop{background:none}.dkpay .bx{background:#FFF6EC;color:#2B2340;width:100%;max-width:420px;border-radius:22px 22px 0 0;padding:20px 18px calc(20px + env(safe-area-inset-bottom));display:grid;gap:10px}.dkpay h3{margin:0 0 4px;font-size:19px}.dkpay button{display:flex;justify-content:space-between;align-items:center;padding:14px 16px;border-radius:14px;border:2px solid rgba(43,35,64,.15);background:#fff;font:600 16px system-ui,sans-serif;color:#2B2340;cursor:pointer}.dkpay button.x{justify-content:center;border:0;background:none;color:#5d5670}</style>
        <div class="bx"><h3>${title}</h3>${list.map((p,i)=>`<button data-i="${i}"><span>${name(p)}${extra?extra(p):""}</span><span>${inr(p.inr)}</span></button>`).join("")}<button class="x" data-i="-1">Not now</button></div>`;
      let got=false;const end=v=>{if(got)return;got=true;d.remove();res(v)};
      d.onclick=e=>{const b=e.target.closest("button");if(!b&&e.target!==d)return;const i=b?+b.dataset.i:-1;end(i>=0?list[i]:null)};d.oncancel=()=>end(null);document.body.appendChild(d);d.showModal()})}
  let rzpLoad=null;
  function razorpay(){return rzpLoad=rzpLoad||(window.Razorpay?Promise.resolve():load("https://checkout.razorpay.com/v1/checkout.js").catch(e=>{rzpLoad=null;throw e}))}
  /* Membership is a subscription that renews by itself (card or UPI AutoPay), like Netflix. Starting one in the free week charges
     nothing until the week ends. months = the plan; true when the family ends up subscribed. */
  async function subscribe(months,action="subscribe"){
    visit("event","pay:start");
    const ord=await fn("plus",{action,months});
    await razorpay();
    /* the app's sheet is a modal dialog that would sit above Razorpay's window; close it (the app restores its state) */
    document.querySelectorAll("dialog[open]").forEach(d=>d.close());
    return new Promise((res,rej)=>{let done=false;const fin=v=>{if(!done){done=true;res(v)}};const unconfirmed=()=>{if(!done){done=true;rej(Object.assign(new Error("paid_unconfirmed"),{code:"paid_unconfirmed"}))}};
      const rzp=new window.Razorpay({key:ord.key_id,subscription_id:ord.subscription_id,name:"DeepKids",description:ord.what,
        prefill:{email:ord.email,name:ord.name},theme:{color:"#8E8DD8"},
        modal:{ondismiss:()=>fin(false)},
        handler:async r=>{try{await fn("plus",{action:"subscribe_verify",...r});await plusStatus();if(plus.subscription&&plus.subscription.status!=="created")fin(true);else unconfirmed()}catch(e){unconfirmed()}}});
      rzp.open()})}
  /* from one plan to another (monthly to yearly): the new one starts the day the current period ends, and is paid for like a new subscription */
  const switchPlan=months=>subscribe(months,"switch");
  async function cancelSubscription(){await fn("plus",{action:"cancel"});await plusStatus();return true}
  /* AI credits, or with {kind:"tutor"} the AI Tutor's own credits: a one-off pack; true when the family has credits of that kind */
  async function upgrade({kind}={}){
    const tutor=kind==="tutor",have=()=>tutor?plus.tutorCredits>0:plusOn();
    const item=await pick(tutor?plus.tutorPacks:plus.packs,tutor?"Top up AI Tutor credits":"Top up AI credits",tutor?tutorPackName:packName);if(!item)return false;
    await razorpay();const ord=await fn("plus",{action:"order",credits:item.credits,kind});
    document.querySelectorAll("dialog[open]").forEach(d=>d.close());
    return new Promise((res,rej)=>{let done=false;const fin=v=>{if(!done){done=true;res(v)}};const unconfirmed=()=>{if(!done){done=true;rej(Object.assign(new Error("paid_unconfirmed"),{code:"paid_unconfirmed"}))}};
      const rzp=new window.Razorpay({key:ord.key_id,order_id:ord.order_id,amount:ord.amount,currency:ord.currency,name:"DeepKids",description:"DeepKids · "+ord.what,
        prefill:{email:ord.email,name:ord.name},theme:{color:"#8E8DD8"},
        modal:{ondismiss:()=>fin(false)},
        handler:async r=>{try{const v=await fn("plus",{action:"verify",...r});plus.credits=v.credits??plus.credits;plus.tutorCredits=v.tutor_credits??plus.tutorCredits;await plusStatus();if((plusOn()||plus.tutorCredits>0)&&!caps.sample&&AI)caps.sample=makeSample();if(have())fin(true);else unconfirmed()}catch(e){unconfirmed()}}});
      rzp.open()})}
  /* after the free week: the app waits here until a subscription is on; what the family did is kept. Nobody is stopped while there is no way to pay */
  function paywall(){visit("event","paywall:open");return new Promise(res=>{
    document.body.innerHTML=`<style>${css}.dkg .plan{justify-content:space-between}.dkg .plan small{font-weight:500;color:#5d5670}.dkg .out{background:none;border:0;color:#5d5670;text-decoration:underline;font-size:15px}</style><div class="dkg"><div class="box" style="text-align:center"><h1>Your free week is over</h1><p>Thank you for trying DeepKids Gurukul. To carry on, choose a plan. Everything your family did is saved and waits for you.</p>
      ${plus.prices.map((p,i)=>`<button class="plan" data-i="${i}"><span>${per(p)}${monthly(p)}</span><span>${inr(p.inr)}</span></button>`).join("")}
      <p id="dkPayMsg" style="color:#c8402f"></p>
      <p style="font-size:13px">Renews automatically (card or UPI AutoPay) until you cancel. You can cancel any time in Settings, then Plan and subscription. AI help (IAm, checking photos) is an extra you top up as you need it. <a href="/terms" target="_blank" rel="noopener">Terms</a> · <a href="/privacy" target="_blank" rel="noopener">Privacy</a></p>
      <button class="out" id="dkCopy">Save a copy of our data</button> <button class="out" id="dkOut">Log out</button></div></div>`;
    $("#dkCopy").onclick=async e=>{const b=e.target;b.disabled=true;b.textContent="Packing…";let say="Saved. You can bring it back in Settings, Your data.";try{await saveCopy()}catch(x){say="Couldn't make the copy just now. Try again."}b.disabled=false;b.textContent="Save a copy of our data";$("#dkPayMsg").textContent=say};
    $("#dkOut").onclick=async()=>{await sb.auth.signOut();location.reload()};
    document.querySelectorAll(".plan").forEach(b=>b.onclick=async()=>{b.disabled=true;let ok=false,checking=false;
      try{ok=await subscribe(plus.prices[+b.dataset.i].months)}catch(e){checking=e?.code==="paid_unconfirmed";console.warn("pay",e)}
      if(ok){location.reload();return}b.disabled=false;$("#dkPayMsg").textContent=checking?"We're checking your payment. Wait a minute and open the app again.":"We didn't get a payment. If your bank shows one, we're checking it: open the app again in a few minutes."})})}

  // everything the family has, as the one file that "Bring in a copy" reads (dataImport in app/src/js/05-storage.js), for when the app itself is waiting for a plan
  async function saveCopy(){const {data:rows,error}=await sb.from("docs").select("path,data").like("path","data/users/"+uid+"/acct_%");if(error)throw error;
    const state=rows.map(r=>r.data).filter(d=>d?.setup).sort((a,b)=>(b.updatedAt||0)-(a.updatedAt||0))[0];if(!state)throw err("not_found");
    const photos={};for(const w of state.work||[])if(String(w.id).startsWith(uid+"/")){const {data}=await sb.storage.from("uploads").download(w.id);if(data)photos[w.id]=await toB64(data)}
    const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify({app:"DeepKids",v:1,exported:new Date().toISOString(),state,photos})],{type:"application/json"}));a.download="DeepKids "+new Date().toISOString().slice(0,10)+".json";a.click()}

  /* ---------- service worker: serves /_blob/ photos from private storage, caches the app ---------- */
  async function startSW(){if(!("serviceWorker" in navigator)||T)return;if(GUEST){navigator.serviceWorker.register("/sw.js").catch(()=>{});return}try{
    const reg=await navigator.serviceWorker.register("/sw.js");
    navigator.serviceWorker.addEventListener("message",async e=>{if(e.data?.type==="token?"&&e.ports[0])e.ports[0].postMessage({token:await token(),base:C.supabaseUrl,key:C.supabaseAnonKey})});
    const send=async()=>{const t=await token();(navigator.serviceWorker.controller||reg.active)?.postMessage({type:"token",token:t,base:C.supabaseUrl,key:C.supabaseAnonKey})};
    if(!navigator.serviceWorker.controller)await new Promise(r=>{navigator.serviceWorker.addEventListener("controllerchange",r,{once:true});setTimeout(r,3000)});
    send().catch(()=>{});sb.auth.onAuthStateChange(()=>send())}catch(e){console.warn("service worker",e)}}

  /* ---------- load the app ---------- */
  // the opening screen, drawn again at once when a tap starts something slow (signing in), so the welcome screen never flashes back
  function showWait(t){document.getElementById("dkLoading")?.remove();const w=document.createElement("div");w.id="dkLoading";w.setAttribute("style","position:fixed;inset:0;height:100dvh;z-index:100000;background:#FCFCF8");
    // a shadow root, so none of the page's own styles (the sign-in screen has plenty) can move the circle off centre
    w.attachShadow({mode:"open"}).innerHTML=`<style>.c{position:absolute;inset:0;display:grid;place-items:center;font:600 18px/1.4 system-ui,sans-serif;color:#1F2440}.w{text-align:center;width:max-content;max-width:90vw}i{display:block;width:56px;height:56px;margin:0 auto 18px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#FFD27A,#E5503A);animation:p 1.2s ease-in-out infinite}p{margin:0;animation:f 1.2s ease-in-out infinite alternate}@keyframes p{0%,100%{transform:scale(.82);opacity:.7}50%{transform:scale(1.08);opacity:1}}@keyframes f{from{opacity:.55}to{opacity:1}}@media(prefers-reduced-motion:reduce){i,p{animation:none}}</style><div class="c"><div class="w"><i></i><p>${t}</p></div></div>`;document.body.appendChild(w)}
  function load(src){return new Promise((res,rej)=>{const s=document.createElement("script");s.src=src;s.onload=res;s.onerror=()=>rej(new Error("load "+src));document.head.appendChild(s)})}
  // a public page links here as /?unit=<id>, or /?open=<key> for a stream, a lens and the rest (app/src/js/12-share.js): keep it on this device (the Google sign-in drops the address) so the app can open it (linkOpen)
  function keepLessonLink(){try{const q=new URLSearchParams(location.search),v=q.get("unit")||q.get("open");if(!v)return;
    if(/^((make|stream|lens|why|paper|triv):)?[a-z0-9.-]{1,80}$/i.test(v)){localStorage.setItem("dk-from-unit",v);sessionStorage.setItem("dk-link","in")}
    q.delete("unit");q.delete("open");history.replaceState(null,"",location.pathname+(q.size?"?"+q:"")+location.hash)}catch(e){}}
  // someone who came by a link opens that one thing without signing in, while their free days last (visitStart in app/src/js/12-share.js); "out" once they go further
  const linkAt=x=>{try{return sessionStorage.getItem("dk-link")===x&&!!localStorage.getItem("dk-from-unit")}catch(e){return false}},linkVisit=()=>linkAt("in"),cameByLink=()=>linkAt("out");
  /* who is signed in. The pass lasts an hour and is renewed over the internet; with none, or one too weak to answer in 6 seconds, the
     family still opens as the person already signed in on this device, and the pass is renewed when the connection is back */
  async function openSession(){let kept=null;try{const k=Object.keys(localStorage).find(k=>/^sb-.+-auth-token$/.test(k));kept=JSON.parse(localStorage.getItem(k));if(!kept?.user?.id)kept=null}catch(e){}
    if(kept&&!navigator.onLine)return kept;
    const asked=sb.auth.getSession().then(({data,error})=>data?.session||(error?.name==="AuthRetryableFetchError"?kept:null));
    return kept?Promise.race([asked,new Promise(r=>setTimeout(()=>r(kept),6000))]):asked}
  async function boot(){
    keepLessonLink();
    // the content comes in parts, each with a version that changes only when it does, so after the first visit they come from the
    // phone's cache. data.json (the light list of everything) and the parts this family needed last time are asked for now, while
    // signing in happens; the app asks for the rest itself (app/src/js/02-parts.js). Not behind the welcome screen: its pictures
    // get the whole connection first
    const getJSON=(u,v)=>fetch(u+"?v="+v).then(r=>{if(!r.ok)throw new Error("load data");return r.json()}),early=()=>{const P=window.DK_PARTS||{},E=window.DK_PARTS_EARLY={};let own="";try{own=localStorage.getItem("dk-parts")||""}catch(e){}
      own.split(",").filter(n=>P[n]).forEach(n=>{E[n]=getJSON("/data-"+n+".json",P[n]);E[n].catch(()=>{})})};
    let _c=null;const content=()=>_c||(early(),_c=getJSON("/data.json",window.DK_DATAV||window.DK_BUILD||"").then(d=>{window.DK_DATA=d}),_c.catch(()=>{}),_c);
    const appSrc="/app.js?v="+(window.DK_APPV||window.DK_BUILD||"");
    try{if(linkVisit()||localStorage.getItem("dk-guest")==="1"||Object.keys(localStorage).some(k=>/^sb-.+-auth-token$/.test(k))){content();fetch(appSrc).catch(()=>{})}}catch(e){content()}
    if(T){sb=T.supabase;session=T.session;uid=session.user.id}
    else{let wantGuest=false;try{wantGuest=localStorage.getItem("dk-guest")==="1"}catch(e){}
      if(ready){sb=window.supabase.createClient(C.supabaseUrl,C.supabaseAnonKey,{auth:{persistSession:true,autoRefreshToken:true,detectSessionInUrl:true,flowType:"pkce"}});
        session=await openSession();saving=keepG(session)}
      if(session){try{localStorage.removeItem("dk-guest")}catch(e){}
        uid=session.user.id;if(location.search.includes("code="))history.replaceState(null,"",location.pathname);
        // the founder is emailed about each new sign-up and sign-in: the sign-in screen leaves a note, and the app says so once it is open again signed in
        try{if(sessionStorage.getItem("dk-signin")){sessionStorage.removeItem("dk-signin");fetch(C.supabaseUrl+"/functions/v1/unit-request",{method:"POST",headers:{"content-type":"application/json",authorization:"Bearer "+session.access_token,apikey:C.supabaseAnonKey},body:JSON.stringify({action:"visit"})}).catch(()=>{})}}catch(e){}
        sb.auth.onAuthStateChange((ev,s)=>{if(ev==="SIGNED_OUT")location.reload();if(s){session=s;saving=keepG(s)}})}
      else if(wantGuest&&!guestOver()){GUEST=true;guestSince()}
      else if(linkVisit()&&!guestOver()){GUEST=VISITOR=true;guestSince()}
      else return signInScreen(guestOver()?`Your ${GUEST_DAYS} free days here are over. Sign in with Google to keep your plan and start your free trial period.`:new URLSearchParams(location.search).get("error_description")||"")}
    if(GUEST)installGuest();else{await plusStatus();if(plus.payments&&!memberOn())await paywall();install()}await startSW();
    const wait=document.getElementById("dkLoading");const lp=wait?.querySelector("p");if(lp)lp.textContent="Getting your lessons ready…";
    await content();await load(appSrc);wait?.remove();
    // over the lesson a link opened: one tap signs them in, their free week starts and the lesson opens again
    if(VISITOR)googleHere(()=>{try{sessionStorage.setItem("dk-link","out")}catch(e){}location.reload()})}
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",boot);else boot();
})();
