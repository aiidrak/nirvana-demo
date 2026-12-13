// 3D salon (Nirvana demosundaki motorun aynısı). TB: masalar {id,s,z,x,y,w,h}
let TB=[];let ZN={};
const s3SetLayout=lay=>{const nt=lay.tables.map(t=>({id:t.id,s:t.seats,z:t.zone,x:t.x,y:t.y,w:t.w,h:t.h,lab:t.label}));ZN={};(lay.zones||[]).forEach(z=>ZN[z.code]=z.name);
 const sig=JSON.stringify(nt)+JSON.stringify(ZN);if(S3.sig&&S3.sig!==sig)s3Reset();S3.sig=sig;TB=nt};
// Plan değişince 3D sahneyi baştan kur
function s3Reset(){try{if(S3.O&&S3.O.stop)S3.O.stop();if(S3.wrap)S3.wrap.remove();const cv=S3.wrap&&S3.wrap.querySelector('canvas'),gl=cv&&(cv.getContext('webgl')||cv.getContext('experimental-webgl'));const x=gl&&gl.getExtension('WEBGL_lose_context');if(x)x.loseContext()}catch(e){}S3.E=null;S3.O=null;S3.wrap=null;S3.lw=null;S3.rng={};S3.labels=[]}
const zName=z=>pick(ZN[z]);
const g=k=>({buf:{de:'Buffet',tr:'Büfe',en:'Buffet'},grill:{de:'Grill',tr:'Izgara',en:'Grill'},park:{de:'Parkplatz',tr:'Otopark',en:'Parking'}}[k]||{})[L]||k;
const isoInfo=()=>{};
function chairsOf(x){const out=[],cs=8,n=x.s;
 if(x.z==='K'&&x.id<=17){for(let i=0;i<n/2;i++)out.push([x.x+x.w+3,x.y+(i+.5)*x.h/(n/2)-cs/2]);out.push(['bench']);return out}
 const long=x.w>=x.h,side=Math.ceil(n/2);
 for(let i=0;i<side;i++){if(long){const px=x.x+(i+.5)*x.w/side-cs/2;out.push([px,x.y-cs-2]);if(out.length<n)out.push([px,x.y+x.h+2])}else{const py=x.y+(i+.5)*x.h/side-cs/2;out.push([x.x-cs-2,py]);if(out.length<n)out.push([x.x+x.w+2,py])}}
 return out.slice(0,n)}
// --- Nirvana 3D salon (kendi WebGL motoru) / 3D-Gastraum ---
// Koordinatlar plandakiyle aynı: x → X, plan y → Z, yükseklik Y (1 birim ≈ 10 cm)
const S3={E:null,O:null,el:null,tops:null,rng:{},labels:[],ok:null,zone:'all',flat:0};
const S3C={wood:'#9a6a40',ok:'#3fae6d',busy:'#a7a39d',no:'#c6a47c',sel:'#f2b53a',cl:'#8f8c87'};
const S3Z={all:{t:[60,0,285],th:-2.05,ph:.92,d:600},W:{t:[110,0,60],th:-1.57,ph:.92,d:300},K:{t:[46,0,276],th:-2.75,ph:.82,d:300},G:{t:[160,0,276],th:-.45,ph:.86,d:300},F:{t:[110,0,490],th:-1.57,ph:.95,d:330},T:{t:[-64,0,276],th:3.05,ph:.82,d:320}};
function s3Supported(){if(S3.ok!==null)return S3.ok;try{const c=document.createElement('canvas');S3.ok=!!(window.WebGLRenderingContext&&(c.getContext('webgl')||c.getContext('experimental-webgl')))}catch(e){S3.ok=false}return S3.ok}
function s3Build(E){const B=GL3.GB,st=new B(),glass=new B(),tops=new B(),bulbs=new B();
 // zemin: parlak açık taş, 40×40 karolar
 for(let i=0;i<6;i++)for(let j=0;j<14;j++){const c=(i+j)%2?'#ebe5da':'#e2dbcf';st.quad([i*36.7,0,j*40],[i*36.7,0,j*40+40],[(i+1)*36.7,0,j*40+40],[(i+1)*36.7,0,j*40],GL3.hex(c))}
 st.box(100,.02,0,20,.1,560,'#f3ede3');
 // teras ahşap deck ve otopark
 for(let k=0;k<14;k++)st.box(-128,0,104+k*24,124,.5,24,k%2?'#a57e57':'#9a744f');
 st.box(-136,0,104,8,9,336,'#6b5a45',0,'#4f7f3a');for(let k=0;k<10;k++)st.sphere(-132,10,112+k*34,4,7,'#4c7a37',0,.8);
 st.box(-290,-.2,40,150,.2,520,'#5c5c5e');for(let k=0;k<13;k++)st.box(-290,0,60+k*36,62,.25,1.4,'#e9e9e9');
 const cars=['#b8bcc2','#2b2f36','#9b1c1c','#e9e9e9','#1f4e7a','#3a3a3a','#c9b28a'];[0,1,2,4,5,7,8,10,11].forEach((k,i)=>{const z=64+k*36,col=cars[i%cars.length];st.box(-284,1,z+5,40,7,24,col);st.box(-276,8,z+7,22,6,20,'#2a3138',0,col);[[-280,z+4],[-252,z+4],[-280,z+29],[-252,z+29]].forEach(([wx,wz])=>st.box(wx,0,wz,7,4,2,'#151515'))});
 // duvarlar: ön cephe (giriş), sağ duvar krem, arka ahşap kemerler
 st.box(0,0,-2,98,30,2,'#efe7da');st.box(122,0,-2,98,30,2,'#efe7da');st.box(96,0,-2,2,30,2,'#4a3a2a');st.box(122,0,-2,2,30,2,'#4a3a2a');st.box(96,26,-2,28,4,2,'#4a3a2a');
 glass.box(98,0,-1.6,24,26,.6,'#bfe3ee');
 st.box(220,0,0,2,30,560,'#efe7da');
 st.box(0,0,560,222,52,3,'#5e3a20');
 [0,1,2].forEach(i=>{const x0=5+i*70,cx=x0+35;st.box(x0-5,0,548,5,52,12,'#6e4628');st.box(x0+70,0,548,5,52,12,'#6e4628');st.box(x0,0,558,70,30,2,'#4a2c17');st.arc(cx,30,548,35,2.6,0,Math.PI,14,'#8a5a36');st.box(x0,0,548,4,30,4,'#7b4f2d');st.box(x0+66,0,548,4,30,4,'#7b4f2d')});
 // sol uzun duvar: boydan boya camekân, dikmeler
 glass.box(-1.4,0,0,1,34,560,'#bfe3ee');for(let z=0;z<=560;z+=40)st.box(-2,0,z,2.4,34,1.6,'#3d4a4f');st.box(-2,33,0,2.4,2,560,'#3d4a4f');
 // banket: petrol mavisi kadife
 st.box(0,0,112,9,4.6,324,'#1f5560',0,'#256673');st.box(0,4.6,112,3.4,8,324,'#1a4a54');for(let z=112;z<436;z+=46)st.box(3.3,4.7,z,.6,7.8,.8,'#133a42');
 // büfe vitrini ve ızgara
 st.box(176,0,104,40,9,132,'#7b4f2d',0,'#8a5a36');glass.box(178,9,106,36,7,128,'#d6eef3');
 const sw=['#e3a24a','#f2d9a0','#7a3d2a','#f3ede0','#c8553d','#6d9a4e'];for(let k=0;k<12;k++)st.box(181+(k%3)*11,9.2,110+Math.floor(k/3)*31,8,2.4,22,sw[k%sw.length]);
 st.box(176,0,268,40,9,168,'#3a3633');st.box(178,9,272,36,.6,160,'#ff7a2a',.9);for(let k=0;k<10;k++)st.box(181,9.7,276+k*16,30,1.2,2,'#2b2725');st.box(174,24,264,44,6,176,'#8b8f93');
 // masalar, ayaklar, sandalyeler
 TB.forEach(x=>{const y=7.2;S3.rng[x.id]=[tops.len];tops.box(x.x,y,x.y,x.w,.9,x.h,S3C.wood);S3.rng[x.id][1]=tops.len;
  st.cyl(x.x+x.w/2,0,x.y+x.h/2,1.1,1.1,y,8,'#3a2a1d');st.cyl(x.x+x.w/2,0,x.y+x.h/2,4,4,.4,10,'#3a2a1d');
  chairsOf(x).forEach((c,i)=>{if(c[0]==='bench')return;const cx=c[0]+4,cz=c[1]+4,tx=x.x+x.w/2,tz=x.y+x.h/2,ang=Math.atan2(cz-tz,cx-tx);const col=x.z==='T'?(i%2?'#d9d4cc':'#6f7377'):((i+x.id)%2?'#2a6f7c':'#efe6d4');
   st.tf(GL3.rotY(ang,cx,cz));st.box(cx-3.4,4,cz-3.4,6.8,1.1,6.8,col);st.box(cx+2.6,5,cz-3.4,1.2,6.5,6.8,col);[[-3,-3],[-3,2.4],[2.4,-3],[2.4,2.4]].forEach(([a,b])=>st.box(cx+a,0,cz+b,.6,4,.6,'#3a2a1d'));st.tf(null)})});
 // sarkıt Edison ampuller: kemerler, banket ve koridor
 const bl=[];[0,1,2].forEach(i=>bl.push([40+i*70,526],[40+i*70,466]));for(let z=130;z<440;z+=60)bl.push([30,z],[74,z]);for(let z=40;z<540;z+=80)bl.push([110,z]);
 bl.forEach(([x,z])=>{st.box(x-.2,26,z-.2,.4,26,.4,'#222');bulbs.sphere(x,25,z,1.6,8,'#ffd27a',1);bulbs.sphere(x,25,z,3.4,8,'#ffb347',1)});
 S3.tops=E.mesh(tops,{dyn:1,spec:.35});E.mesh(st,{spec:.12});E.mesh(bulbs,{spec:0});E.mesh(glass,{alpha:.22,spec:.6});
 S3.boxes=TB.map(x=>({id:x.id,mn:[x.x-2,0,x.y-2],mx:[x.x+x.w+2,9,x.y+x.h+2]}))}
function s3Labels(){const L=S3.lw;if(!L)return;L.innerHTML='';S3.labels=[];
 TB.forEach(x=>{const d=document.createElement('span');d.className='l3 tb';d.textContent=x.lab||x.id;L.appendChild(d);S3.labels.push({el:d,p:[x.x+x.w/2,10.5,x.y+x.h/2],tb:x.id})});
 [['W',110,10],['K',30,276],['G',150,240],['F',110,470],['T',-64,276],['buf',196,170],['grill',196,350],['park',-240,300]].forEach(([z,x,y])=>{const d=document.createElement('span');d.className='l3 z'+(ZN[z]?'':' o');d.textContent=ZN[z]?zName(z):g(z);L.appendChild(d);S3.labels.push({el:d,p:[x,ZN[z]?40:26,y],z})})}
function s3After(){const E=S3.E;if(!E)return;S3.labels.forEach(l=>{const q=E.project(l.p);if(!q){l.el.style.display='none';return}l.el.style.display='';l.el.style.transform=`translate(${q[0]}px,${q[1]}px) translate(-50%,-50%)`;if(l.tb){const far=E.cam.d>480;l.el.style.opacity=far&&!l.hot?'0':'1'}})}
function s3Mount(box){if(!s3Supported())return false;
 try{if(!S3.E){const cv=document.createElement('canvas');cv.className='c3';S3.E=GL3.create(cv,{bg:'#1b140e',light:{L:[-.35,1,.25],sky:[.66,.6,.52],gnd:[.28,.22,.17],lc:[.55,.48,.38]}});if(!S3.E){S3.ok=false;return false}
   s3Build(S3.E);S3.lw=document.createElement('div');S3.lw.className='l3w';s3Labels();Object.assign(S3.E.cam,{t:S3Z.all.t.slice(),th:S3Z.all.th,ph:S3Z.all.ph,d:S3Z.all.d});
   S3.wrap=document.createElement('div');S3.wrap.className='w3';S3.wrap.appendChild(cv);S3.wrap.appendChild(S3.lw);
   S3.O=GL3.orbit(S3.E,S3.wrap,{map:1,phMin:.05,phMax:1.45,dMin:50,dMax:900,tMin:[-160,0,-40],tMax:[240,0,600],dbl:(x,y)=>{const r=S3.E.ray(x,y);if(r.d[1]>=0)return;const k=-r.o[1]/r.d[1];S3.O.go({t:[r.o[0]+r.d[0]*k,0,r.o[2]+r.d[2]*k],d:Math.max(90,S3.E.cam.d*.55)},500)},tap:(x,y)=>{const r=S3.E.ray(x,y);let best=null;S3.boxes.forEach(b=>{const t=S3.E.hitBox(r,b.mn,b.mx);if(t!==null&&(!best||t<best.t))best={t,id:b.id}});if(best)(S3.onTap||isoInfo)(best.id)},after:s3After})}
  box.prepend(S3.wrap);if(!box.querySelector('.s3c'))box.insertAdjacentHTML('beforeend',`<div class="s3c">${[['l','⟲'],['r','⟳'],['tilt','⇅'],['in','+'],['out','−'],['home','⌂']].map(([k,c])=>`<button type="button" data-s3="${k}" aria-label="${k}">${c}</button>`).join('')}</div>`);S3.O.fit();S3.O.req();return true}catch(e){console.warn('3D',e);S3.ok=false;return false}}
function s3Paint(stateOf){if(!S3.E)return;const m=S3.tops;TB.forEach(x=>{const c=stateOf(x.id),[a,b]=S3.rng[x.id];S3.E.recolor(m,a,b,S3C[c]||S3C.wood)});S3.E.flush(m);
 S3.labels.forEach(l=>{if(l.tb){const c=stateOf(l.tb);l.hot=c==='sel'||c==='ok';l.el.classList.toggle('sel',c==='sel')}});S3.O&&S3.O.req()}
function s3Zone(z){S3.zone=z;if(!S3.O)return;const p=S3Z[z]||S3Z.all;S3.O.go({t:p.t.slice(),th:p.th,ph:S3.flat?.06:p.ph,d:S3.flat?p.d*1.15:p.d})}
function s3Flat(on){S3.flat=on;if(!S3.O)return;const p=S3Z[S3.zone]||S3Z.all;S3.O.go(on?{ph:.06,th:-1.5708,d:p.d*1.15,t:p.t.slice()}:{ph:p.ph,th:p.th,d:p.d,t:p.t.slice()})}

document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-s3]');if(!b||!S3.O||!S3.E)return;e.stopPropagation();const C=S3.E.cam,k=b.dataset.s3;
 if(k==='l')S3.O.go({th:C.th-Math.PI/4},450);if(k==='r')S3.O.go({th:C.th+Math.PI/4},450);if(k==='in')S3.O.go({d:Math.max(50,C.d*.7)},350);if(k==='out')S3.O.go({d:Math.min(900,C.d*1.4)},350);if(k==='tilt')S3.O.go({ph:C.ph>.6?.12:.95},450);if(k==='home'){S3.flat=0;s3Zone('all')}},true);
