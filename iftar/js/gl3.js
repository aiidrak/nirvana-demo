// --- Küçük WebGL motoru (dış kütüphane yok) / Mini-WebGL-Engine ohne externe Bibliothek ---
const GL3=(()=>{
 const hex=c=>{if(Array.isArray(c))return c;let h=c.slice(1);if(h.length===3)h=h.split('').map(x=>x+x).join('');const n=parseInt(h,16);return[(n>>16&255)/255,(n>>8&255)/255,(n&255)/255]};
 // 4x4 matris (sütun sıralı)
 const M={id:()=>[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],
  mul:(a,b)=>{const o=new Array(16);for(let i=0;i<4;i++)for(let j=0;j<4;j++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+j]*b[i*4+k];o[i*4+j]=s}return o},
  persp:(f,a,n,fa)=>{const t=1/Math.tan(f/2);return[t/a,0,0,0,0,t,0,0,0,0,(fa+n)/(n-fa),-1,0,0,2*fa*n/(n-fa),0]},
  look:(e,c,u)=>{let z=[e[0]-c[0],e[1]-c[1],e[2]-c[2]],l=Math.hypot(...z);z=z.map(v=>v/l);let x=[u[1]*z[2]-u[2]*z[1],u[2]*z[0]-u[0]*z[2],u[0]*z[1]-u[1]*z[0]];l=Math.hypot(...x);x=x.map(v=>v/l);const y=[z[1]*x[2]-z[2]*x[1],z[2]*x[0]-z[0]*x[2],z[0]*x[1]-z[1]*x[0]];
   return[x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-(x[0]*e[0]+x[1]*e[1]+x[2]*e[2]),-(y[0]*e[0]+y[1]*e[1]+y[2]*e[2]),-(z[0]*e[0]+z[1]*e[1]+z[2]*e[2]),1]},
  inv:m=>{const a=m,o=new Array(16);const b00=a[0]*a[5]-a[1]*a[4],b01=a[0]*a[6]-a[2]*a[4],b02=a[0]*a[7]-a[3]*a[4],b03=a[1]*a[6]-a[2]*a[5],b04=a[1]*a[7]-a[3]*a[5],b05=a[2]*a[7]-a[3]*a[6],b06=a[8]*a[13]-a[9]*a[12],b07=a[8]*a[14]-a[10]*a[12],b08=a[8]*a[15]-a[11]*a[12],b09=a[9]*a[14]-a[10]*a[13],b10=a[9]*a[15]-a[11]*a[13],b11=a[10]*a[15]-a[11]*a[14];
   let d=b00*b11-b01*b10+b02*b09+b03*b08-b04*b07+b05*b06;if(!d)return M.id();d=1/d;
   o[0]=(a[5]*b11-a[6]*b10+a[7]*b09)*d;o[1]=(a[2]*b10-a[1]*b11-a[3]*b09)*d;o[2]=(a[13]*b05-a[14]*b04+a[15]*b03)*d;o[3]=(a[10]*b04-a[9]*b05-a[11]*b03)*d;o[4]=(a[6]*b08-a[4]*b11-a[7]*b07)*d;o[5]=(a[0]*b11-a[2]*b08+a[3]*b07)*d;o[6]=(a[14]*b02-a[12]*b05-a[15]*b01)*d;o[7]=(a[8]*b05-a[10]*b02+a[11]*b01)*d;o[8]=(a[4]*b10-a[5]*b08+a[7]*b06)*d;o[9]=(a[1]*b08-a[0]*b10-a[3]*b06)*d;o[10]=(a[12]*b04-a[13]*b02+a[15]*b00)*d;o[11]=(a[9]*b02-a[8]*b04-a[11]*b00)*d;o[12]=(a[5]*b07-a[4]*b09-a[6]*b06)*d;o[13]=(a[0]*b09-a[1]*b07+a[2]*b06)*d;o[14]=(a[13]*b01-a[12]*b03-a[14]*b00)*d;o[15]=(a[8]*b03-a[9]*b01+a[10]*b00)*d;return o}};
 // Geometri oluşturucu: konum, normal, renk, uv, ışıma
 class GB{constructor(){this.p=[];this.n=[];this.c=[];this.u=[];this.e=[];this.xf=null}
  get len(){return this.p.length/3}
  tf(f){this.xf=f;return this}
  v(x,y,z,nx,ny,nz,c,u=0,w=0,e=0){if(this.xf){const r=this.xf(x,y,z,nx,ny,nz);x=r[0];y=r[1];z=r[2];nx=r[3];ny=r[4];nz=r[5]}this.p.push(x,y,z);this.n.push(nx,ny,nz);this.c.push(c[0],c[1],c[2]);this.u.push(u,w);this.e.push(e)}
  tri(a,b,d,c,e){const n=norm(a,b,d);this.v(...a,...n,c,0,0,e);this.v(...b,...n,c,0,0,e);this.v(...d,...n,c,0,0,e)}
  quad(a,b,d,f,c,e=0,uv){const n=norm(a,b,d),U=uv||[[0,0],[1,0],[1,1],[0,1]];[[a,0],[b,1],[d,2],[a,0],[d,2],[f,3]].forEach(([p,i])=>this.v(p[0],p[1],p[2],...n,c,U[i][0],U[i][1],e))}
  box(x,y,z,w,h,d,col,e=0,top){const c=hex(col),t=top?hex(top):c,X=x+w,Y=y+h,Z=z+d;
   this.quad([x,Y,z],[x,Y,Z],[X,Y,Z],[X,Y,z],t,e);this.quad([x,y,Z],[x,y,z],[X,y,z],[X,y,Z],c,e);
   this.quad([x,y,Z],[X,y,Z],[X,Y,Z],[x,Y,Z],c,e);this.quad([X,y,z],[x,y,z],[x,Y,z],[X,Y,z],c,e);
   this.quad([X,y,Z],[X,y,z],[X,Y,z],[X,Y,Z],c,e);this.quad([x,y,z],[x,y,Z],[x,Y,Z],[x,Y,z],c,e);return this}
  // dönen profil: pr=[[r,y],...] aşağıdan yukarı
  lathe(x,y,z,pr,seg,col,e=0,sx=1,sz=1,capTop){const c=hex(col);
   for(let i=0;i<pr.length-1;i++){const[r0,y0]=pr[i],[r1,y1]=pr[i+1];for(let s=0;s<seg;s++){const a0=s/seg*Math.PI*2,a1=(s+1)/seg*Math.PI*2;
    const P=(r,yy,a)=>[x+Math.cos(a)*r*sx,y+yy,z+Math.sin(a)*r*sz];const dr=r1-r0,dy=y1-y0,L=Math.hypot(dr,dy)||1;
    const nrm=a=>[Math.cos(a)*dy/L,-dr/L,Math.sin(a)*dy/L];const p00=P(r0,y0,a0),p01=P(r0,y0,a1),p10=P(r1,y1,a0),p11=P(r1,y1,a1);
    [[p00,a0],[p10,a0],[p11,a1],[p00,a0],[p11,a1],[p01,a1]].forEach(([p,a])=>{const nn=nrm(a);this.v(p[0],p[1],p[2],nn[0],nn[1],nn[2],c,0,0,e)})}}
   if(capTop){const[r,yy]=pr[pr.length-1];this.disc(x,y+yy,z,r*sx,r*sz,seg,capTop,e)}return this}
  disc(x,y,z,rx,rz,seg,col,e=0,down){const c=hex(col);for(let s=0;s<seg;s++){const a0=s/seg*Math.PI*2,a1=(s+1)/seg*Math.PI*2,p0=[x+Math.cos(a0)*rx,y,z+Math.sin(a0)*rz],p1=[x+Math.cos(a1)*rx,y,z+Math.sin(a1)*rz],ny=down?-1:1;
   const uv=a=>[.5+Math.cos(a)*.5,.5+Math.sin(a)*.5];const t=down?[[x,y,z],p0,p1]:[[x,y,z],p1,p0],uu=down?[[.5,.5],uv(a0),uv(a1)]:[[.5,.5],uv(a1),uv(a0)];
   t.forEach((p,i)=>this.v(p[0],p[1],p[2],0,ny,0,c,uu[i][0],uu[i][1],e))}return this}
  cyl(x,y,z,r0,r1,h,seg,col,e=0,cap=true,sx=1,sz=1){this.lathe(x,y,z,[[r0,0],[r1,h]],seg,col,e,sx,sz,cap?col:null);return this}
  sphere(x,y,z,r,seg,col,e=0,sy=1,sx=1,sz=1){const c=hex(col),rs=Math.max(3,seg>>1);
   for(let i=0;i<rs;i++){const t0=i/rs*Math.PI,t1=(i+1)/rs*Math.PI;for(let s=0;s<seg;s++){const a0=s/seg*Math.PI*2,a1=(s+1)/seg*Math.PI*2;
    const P=(t,a)=>[Math.sin(t)*Math.cos(a),Math.cos(t),Math.sin(t)*Math.sin(a)];const q=[P(t0,a0),P(t1,a0),P(t1,a1),P(t0,a1)];
    [[0,1,2],[0,2,3]].forEach(tt=>tt.forEach(k=>{const n=q[k];this.v(x+n[0]*r*sx,y+n[1]*r*sy,z+n[2]*r*sz,n[0],n[1],n[2],c,0,0,e)}))}}return this}
  // çokgen kalıp: poly=[[x,z],...] saat yönünün tersine, y0'dan h kadar
  extrude(poly,y0,h,col,top,e=0){const c=hex(col),t=top?hex(top):c,n=poly.length;
   for(let i=1;i<n-1;i++){this.v(poly[0][0],y0+h,poly[0][1],0,1,0,t,0,0,e);this.v(poly[i+1][0],y0+h,poly[i+1][1],0,1,0,t,0,0,e);this.v(poly[i][0],y0+h,poly[i][1],0,1,0,t,0,0,e)}
   for(let i=0;i<n;i++){const a=poly[i],b=poly[(i+1)%n];this.quad([a[0],y0,a[1]],[b[0],y0,b[1]],[b[0],y0+h,b[1]],[a[0],y0+h,a[1]],c,e)}return this}
  // yay (kemer): xz düzleminde ya da dikey
  arc(cx,cy,cz,R,r,a0,a1,seg,col,e=0,ax='x'){if(typeof e==='string'){ax=e;e=0}const c=hex(col),rs=6;for(let i=0;i<seg;i++)for(let j=0;j<rs;j++){const u0=a0+(a1-a0)*i/seg,u1=a0+(a1-a0)*(i+1)/seg,v0=j/rs*Math.PI*2,v1=(j+1)/rs*Math.PI*2;
    const P=(u,v)=>{const rr=R+r*Math.cos(v),px=Math.cos(u)*rr,py=Math.sin(u)*rr,pz=r*Math.sin(v);const nx=Math.cos(u)*Math.cos(v),ny=Math.sin(u)*Math.cos(v),nz=Math.sin(v);return ax==='x'?[cx+px,cy+py,cz+pz,nx,ny,nz]:ax==='y'?[cx+px,cy+pz,cz+py,nx,nz,ny]:[cx+pz,cy+py,cz+px,nz,ny,nx]};
    const q=[P(u0,v0),P(u1,v0),P(u1,v1),P(u0,v1)];[[0,1,2],[0,2,3]].forEach(tt=>tt.forEach(k=>{const p=q[k];this.v(p[0],p[1],p[2],p[3],p[4],p[5],c,0,0,e)}))}return this}
 }
 function norm(a,b,c){const u=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],v=[c[0]-a[0],c[1]-a[1],c[2]-a[2]];const n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],l=Math.hypot(...n)||1;return n.map(x=>x/l)}
 const rotY=(a,ox=0,oz=0,tx=0,ty=0,tz=0)=>(x,y,z,nx,ny,nz)=>{const c=Math.cos(a),s=Math.sin(a),X=x-ox,Z=z-oz;return[ox+X*c-Z*s+tx,y+ty,oz+X*s+Z*c+tz,nx*c-nz*s,ny,nx*s+nz*c]};
 const rotZ=(a,ox,oy)=>(x,y,z,nx,ny,nz)=>{const c=Math.cos(a),s=Math.sin(a),X=x-ox,Y=y-oy;return[ox+X*c-Y*s,oy+X*s+Y*c,z,nx*c-ny*s,nx*s+ny*c,nz]};
 const VS=`attribute vec3 p;attribute vec3 n;attribute vec3 c;attribute vec2 uv;attribute float e;uniform mat4 VP;varying vec3 vN;varying vec3 vC;varying vec2 vU;varying float vE;varying vec3 vP;void main(){vN=n;vC=c;vU=uv;vE=e;vP=p;gl_Position=VP*vec4(p,1.0);}`;
 const FS=`precision mediump float;varying vec3 vN;varying vec3 vC;varying vec2 vU;varying float vE;varying vec3 vP;uniform sampler2D tx;uniform float useTx;uniform float alpha;uniform vec3 L;uniform vec3 sky;uniform vec3 gnd;uniform vec3 lc;uniform vec3 eye;uniform float spec;
 void main(){vec3 n=normalize(vN);if(dot(n,eye-vP)<0.0)n=-n;vec3 col=vC;if(useTx>0.5){vec4 t=texture2D(tx,vU);col*=t.rgb;}float d=max(dot(n,normalize(L)),0.0);vec3 amb=mix(gnd,sky,n.y*0.5+0.5);vec3 v=normalize(eye-vP);vec3 h=normalize(normalize(L)+v);float sp=pow(max(dot(n,h),0.0),32.0)*spec;
 vec3 o=col*(amb+lc*d)+sp*vec3(1.0,0.95,0.85);o=mix(o,col*1.2,vE);gl_FragColor=vec4(o,alpha);}`;
 function create(canvas,opt={}){
  const gl=canvas.getContext('webgl',{antialias:true,alpha:false,preserveDrawingBuffer:!!opt.keep})||canvas.getContext('experimental-webgl');if(!gl)return null;
  const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o));return o};
  const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
  const A={},U={};['p','n','c','uv','e'].forEach(k=>A[k]=gl.getAttribLocation(pr,k));['VP','tx','useTx','alpha','L','sky','gnd','lc','eye','spec'].forEach(k=>U[k]=gl.getUniformLocation(pr,k));
  gl.enable(gl.DEPTH_TEST);gl.disable(gl.CULL_FACE);
  const meshes=[];const bg=hex(opt.bg||'#1d1610');
  function mesh(g,o={}){const m={n:g.len,alpha:o.alpha??1,tex:o.tex?texture(o.tex):null,spec:o.spec??.15,two:!!o.two,b:{}};
   const buf=(k,arr,sz)=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(arr),k==='c'&&o.dyn?gl.DYNAMIC_DRAW:gl.STATIC_DRAW);m.b[k]=[b,sz]};
   buf('p',g.p,3);buf('n',g.n,3);buf('c',g.c,3);buf('uv',g.u,2);buf('e',g.e,1);if(o.dyn)m.carr=new Float32Array(g.c);meshes.push(m);return m}
  function recolor(m,from,to,col){const c=hex(col);for(let i=from;i<to;i++){m.carr[i*3]=c[0];m.carr[i*3+1]=c[1];m.carr[i*3+2]=c[2]}}
  function flush(m){gl.bindBuffer(gl.ARRAY_BUFFER,m.b.c[0]);gl.bufferSubData(gl.ARRAY_BUFFER,0,m.carr)}
  function texture(cv){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,cv);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);return t}
  const cam={t:[110,0,280],th:-2.2,ph:.9,d:420,fov:.75,VP:null,eye:null};
  function camMat(){const W=canvas.width,H=canvas.height,e=[cam.t[0]+cam.d*Math.sin(cam.ph)*Math.cos(cam.th),cam.t[1]+cam.d*Math.cos(cam.ph),cam.t[2]+cam.d*Math.sin(cam.ph)*Math.sin(cam.th)];
   cam.eye=e;cam.VP=M.mul(M.persp(cam.fov,W/H,Math.max(1,cam.d*.02),cam.d*6+800),M.look(e,cam.t,[0,1,0]));return cam.VP}
  const light=opt.light||{L:[-.4,1,.3],sky:[.62,.56,.5],gnd:[.25,.2,.16],lc:[.62,.55,.45]};
  function draw(){const W=canvas.width,H=canvas.height;gl.viewport(0,0,W,H);gl.clearColor(bg[0],bg[1],bg[2],1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
   const VP=camMat();gl.uniformMatrix4fv(U.VP,false,VP);gl.uniform3fv(U.L,light.L);gl.uniform3fv(U.sky,light.sky);gl.uniform3fv(U.gnd,light.gnd);gl.uniform3fv(U.lc,light.lc);gl.uniform3fv(U.eye,cam.eye);
   const order=meshes.filter(m=>m.alpha>=1).concat(meshes.filter(m=>m.alpha<1));
   order.forEach(m=>{if(m.hidden)return;for(const k in m.b){const[b,sz]=m.b[k];if(A[k]<0)continue;gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.enableVertexAttribArray(A[k]);gl.vertexAttribPointer(A[k],sz,gl.FLOAT,false,0,0)}
    if(m.alpha<1){gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false)}else{gl.disable(gl.BLEND);gl.depthMask(true)}
        gl.uniform1f(U.alpha,m.alpha);gl.uniform1f(U.spec,m.spec);gl.uniform1f(U.useTx,m.tex?1:0);if(m.tex){gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,m.tex);gl.uniform1i(U.tx,0)}
    gl.drawArrays(gl.TRIANGLES,0,m.n)});gl.depthMask(true)}
  function ray(px,py){const W=canvas.clientWidth,H=canvas.clientHeight,x=px/W*2-1,y=1-py/H*2,I=M.inv(cam.VP);
   const un=(z)=>{const v=[x,y,z,1],o=[0,0,0,0];for(let i=0;i<4;i++)o[i]=I[i]*v[0]+I[4+i]*v[1]+I[8+i]*v[2]+I[12+i]*v[3];return[o[0]/o[3],o[1]/o[3],o[2]/o[3]]};
   const a=un(-1),b=un(1),d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],l=Math.hypot(...d);return{o:a,d:d.map(v=>v/l)}}
  function hitBox(r,mn,mx){let t0=-1e9,t1=1e9;for(let i=0;i<3;i++){if(Math.abs(r.d[i])<1e-9){if(r.o[i]<mn[i]||r.o[i]>mx[i])return null;continue}let a=(mn[i]-r.o[i])/r.d[i],b=(mx[i]-r.o[i])/r.d[i];if(a>b)[a,b]=[b,a];t0=Math.max(t0,a);t1=Math.min(t1,b);if(t0>t1)return null}return t0>0?t0:null}
  function project(p){const V=cam.VP,x=V[0]*p[0]+V[4]*p[1]+V[8]*p[2]+V[12],y=V[1]*p[0]+V[5]*p[1]+V[9]*p[2]+V[13],w=V[3]*p[0]+V[7]*p[1]+V[11]*p[2]+V[15];if(w<=0)return null;return[(x/w*.5+.5)*canvas.clientWidth,(1-(y/w*.5+.5))*canvas.clientHeight]}
  function dispose(){const ext=gl.getExtension('WEBGL_lose_context');ext&&ext.loseContext()}
  return {gl,mesh,recolor,flush,draw,cam,ray,hitBox,project,dispose,meshes,canvas}
 }
 // Kamera kontrolü: tek parmak/fare döndür, iki parmak/tekerlek yakınlaştır, iki parmak kaydır, dokun seç
 function orbit(E,el,o={}){const P=new Map();let last=null,moved=0,t0=0,anim=null,raf=0,stopped=false,vth=0,vph=0,lt=0,lastTap=0,panBtn=false;const C=E.cam;
  const req=()=>{if(!raf)raf=requestAnimationFrame(frame)};
  function frame(ts){raf=0;if(stopped||!E.canvas.isConnected)return;let again=false;if(anim){const k=Math.min(1,(ts-anim.s)/anim.dur),q=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;['th','ph','d'].forEach(x=>C[x]=anim.a[x]+(anim.b[x]-anim.a[x])*q);C.t=anim.a.t.map((v,i)=>v+(anim.b.t[i]-v)*q);if(k<1)again=true;else anim=null}
   if(o.auto&&!P.size&&!anim){C.th+=o.auto;again=true}
   if(!P.size&&!anim&&(Math.abs(vth)>.0004||Math.abs(vph)>.0004)){C.th+=vth;C.ph+=vph;vth*=.92;vph*=.92;lim();again=true}
   if(!P.size&&!anim&&(Math.abs(vpx)>.3||Math.abs(vpy)>.3)){pan(vpx,vpy);vpx*=.85;vpy*=.85;again=true}fit();E.draw();o.after&&o.after();if(again)req()}
  function fit(){const W=el.clientWidth,H=el.clientHeight,pr=Math.min(2,window.devicePixelRatio||1);if(E.canvas.width!==Math.round(W*pr)||E.canvas.height!==Math.round(H*pr)){E.canvas.width=Math.round(W*pr);E.canvas.height=Math.round(H*pr)}}
  const lim=()=>{C.ph=Math.max(o.phMin??.12,Math.min(o.phMax??1.42,C.ph));C.d=Math.max(o.dMin??40,Math.min(o.dMax??900,C.d));if(o.tMin){C.t[0]=Math.max(o.tMin[0],Math.min(o.tMax[0],C.t[0]));C.t[2]=Math.max(o.tMin[2],Math.min(o.tMax[2],C.t[2]))}};
  const pan=(mx,my)=>{const s=C.d/el.clientHeight*.4,c=Math.cos(C.th),sn=Math.sin(C.th),fy=1/Math.max(.7,Math.cos(C.ph));C.t[0]+=s*(-sn*mx-c*my*fy);C.t[2]+=s*(c*mx-sn*my*fy);lim();req()};let vpx=0,vpy=0;
  el.addEventListener('pointerdown',e=>{el.setPointerCapture(e.pointerId);P.set(e.pointerId,[e.clientX,e.clientY]);moved=0;t0=performance.now();anim=null;last=null;vth=0;vph=0;vpx=0;vpy=0;panBtn=e.button===2||e.button===1||e.shiftKey||e.ctrlKey});
  el.addEventListener('contextmenu',e=>e.preventDefault());
  el.addEventListener('pointermove',e=>{if(!P.has(e.pointerId))return;const pr=P.get(e.pointerId),dx=e.clientX-pr[0],dy=e.clientY-pr[1];P.set(e.pointerId,[e.clientX,e.clientY]);moved+=Math.abs(dx)+Math.abs(dy);
   if(P.size===1){const map=o.map&&e.pointerType!=='mouse';if(map?!panBtn:panBtn){pan(dx,dy);vpx=dx;vpy=dy;lt=performance.now();return}const a=dx*.012,b=-dy*.008;C.th+=a;C.ph+=b;vth=a;vph=b;lt=performance.now();lim();req()}
   else if(P.size===2){const[a,b]=[...P.values()],dist=Math.hypot(a[0]-b[0],a[1]-b[1]),ang=Math.atan2(b[1]-a[1],b[0]-a[0]),mid=[(a[0]+b[0])/2,(a[1]+b[1])/2];if(last){C.d*=last.dist/dist;let da=ang-last.ang;if(da>Math.PI)da-=2*Math.PI;if(da<-Math.PI)da+=2*Math.PI;C.th-=da;const my=mid[1]-last.mid[1],mx=mid[0]-last.mid[0];if(o.map){C.ph-=my*.006;pan(mx*.8,0)}else pan(mx*.5,my*.5);lim();req()}last={dist,mid,ang};vth=vph=vpx=vpy=0}});
  const up=e=>{if(!P.has(e.pointerId))return;P.delete(e.pointerId);last=null;if(performance.now()-lt>80){vth=0;vph=0;vpx=0;vpy=0}if(P.size)vth=vph=vpx=vpy=0;req();if(!P.size&&moved<8&&performance.now()-t0<500){const r=el.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,n=performance.now();if(n-lastTap<320&&o.dbl){lastTap=0;o.dbl(x,y)}else{lastTap=n;o.tap&&o.tap(x,y)}}};
  el.addEventListener('pointerup',up);el.addEventListener('pointercancel',e=>{P.delete(e.pointerId);last=null});
  el.addEventListener('wheel',e=>{e.preventDefault();C.d*=Math.exp(e.deltaY*.0012);lim();req()},{passive:false});
  const go=(b,dur=800)=>{anim={s:performance.now(),dur,a:{th:C.th,ph:C.ph,d:C.d,t:C.t.slice()},b:{th:b.th??C.th,ph:b.ph??C.ph,d:b.d??C.d,t:b.t||C.t}};
   while(anim.b.th-anim.a.th>Math.PI)anim.b.th-=Math.PI*2;while(anim.a.th-anim.b.th>Math.PI)anim.b.th+=Math.PI*2;req()};
  return {req,go,fit,stop:()=>{stopped=true}}}
 const canvasTex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c};
 return {GB,M,create,orbit,hex,rotY,rotZ,canvasTex}
})();
