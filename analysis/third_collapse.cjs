// Exact integer projective geometry; no floating point geometric predicates.
const fs = require('node:fs');
const {Worker,isMainThread,workerData,parentPort}=require('node:worker_threads');
const BASE=[[1,6,24],[2,5,-7],[6,10,-5],[3,3,-31],[3,2,-13],[14,6,-83],[33,6,23],[145,-6,-541],[88,-20,-185],[6,-3,-56],[15,-12,-62],[25,-30,-168],[3,-6,20],[1,-4,-3],[5,-30,48],[114,-114,3811]].map(l=>l.map(BigInt));
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a;}
function norm(v){let g=v.reduce(gcd,0n);if(!g)return null;v=v.map(x=>x/g);let s=v[2]||v[0]||v[1];return s<0n?v.map(x=>-x):v;}
const cross=(a,b)=>norm([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]);
const dot=(a,p)=>a[0]*p[0]+a[1]*p[1]+a[2]*p[2];
const serial=L=>L.map(l=>l.map(String));
function geometry(L,slow=false){
 const n=L.length, pts=[], ids=new Map(), incidence=[], pair=Array.from({length:n},()=>Array(n).fill(-1));let parallels=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  let p=cross(L[i],L[j]);if(!p)return null;if(p[2]===0n){parallels++;continue;}
  let key=p.join(','),id=ids.get(key);if(id===undefined){id=pts.length;ids.set(key,id);pts.push(p);incidence.push(new Set());}
  incidence[id].add(i);incidence[id].add(j);pair[i][j]=pair[j][i]=id;
 }
 const orders=Array.from({length:n},()=>[]), positions=Array.from({length:n},()=>new Map());
 incidence.forEach((ls,id)=>ls.forEach(i=>orders[i].push(id)));
 orders.forEach((o,i)=>{let axis=L[i][1]!==0n?0:1;o.sort((u,v)=>{let d=pts[u][axis]*pts[v][2]-pts[v][axis]*pts[u][2];return d<0n?-1:d>0n?1:0});o.forEach((v,k)=>positions[i].set(v,k));});
 const owners=orders.map(o=>Array(Math.max(0,o.length-1)).fill(0)), tri=[];
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++){
  let ab=pair[a][b],ac=pair[a][c],bc=pair[b][c];if(ab<0||ac<0||bc<0||ab===ac)continue;
  if(Math.abs(positions[a].get(ab)-positions[a].get(ac))!==1||Math.abs(positions[b].get(ab)-positions[b].get(bc))!==1||Math.abs(positions[c].get(ac)-positions[c].get(bc))!==1)continue;
  tri.push([a,b,c]);for(let [i,u,v] of [[a,ab,ac],[b,ab,bc],[c,ac,bc]])owners[i][Math.min(positions[i].get(u),positions[i].get(v))]++;
 }
 if(slow){let check=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++){
  let v=[pair[a][b],pair[a][c],pair[b][c]];if(v.some(x=>x<0)||new Set(v).size!==3)continue;
  if(L.every((l,i)=>[a,b,c].includes(i)||! (v.some(x=>dot(l,pts[x])>0n)&&v.some(x=>dot(l,pts[x])<0n))))check.push([a,b,c]);
 }if(JSON.stringify(check)!==JSON.stringify(tri))throw Error('independent triangle counters disagree');}
 let E=owners.flat().length,m=owners.flat().filter(x=>x===0).length,sh=owners.flat().filter(x=>x===2).length;
 if(owners.flat().some(x=>x>2)||3*tri.length!==E-m+sh)throw Error('ownership identity');
 const multiple=incidence.filter(s=>s.size>2),t3=multiple.filter(s=>s.size===3).length,higher=multiple.filter(s=>s.size>3).length;
 const loss=multiple.reduce((a,s)=>a+s.size*(s.size-2),0);
 if(E!==n*(n-2)-loss-2*parallels)throw Error('segment identity');
 const covered=new Set(multiple.flatMap(s=>[...s])),bad=[];let perfectClean=0,singleClean=0;
 for(let i=0;i<n;i++)if(!covered.has(i)&&owners[i].length&&!owners[i].includes(0)){
  perfectClean++;let singles=0;for(let v of [orders[i][0],orders[i].at(-1)]){
   let j=[...incidence[v]].find(j=>j!==i);if(v!==orders[j][0]&&v!==orders[j].at(-1))singles++;
  }singleClean+=singles;if(!singles)bad.push(i);
 }
 return {T:tri.length,E,m,sh,t3,higher,parallels,covered:covered.size,perfectClean,singleClean,bad,pair,pts,orders,owners,incidence};
}
function random(seed){let s=seed>>>0;return n=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;};}
function classify(L,r){
 if(!r||r.parallels||r.higher||r.t3!==3)return null;
 const {orders,owners,incidence}=r,n=L.length;
 const multi=incidence.map((s,i)=>s.size===3?i:-1).filter(i=>i>=0),ms=new Set(multi);
 const dirty=new Set(multi.flatMap(p=>[...incidence[p]]));
 const joins=[];for(let z=0;z<3;z++)for(let t=z+1;t<3;t++){
  let h=[...incidence[multi[z]]].find(h=>incidence[multi[t]].has(h));if(h!==undefined)joins.push([z,t,h]);
 }
 if(joins.length<2)return null;
 const type=joins.length===2?'path':new Set(joins.map(x=>x[2])).size===1?'collinear':'triangle';
 const shared=[],local=[[],[],[]],ext=[[],[],[]],connectors=[],tails=new Set(),tailEnds=new Set();
 owners.forEach((o,h)=>o.forEach((v,k)=>{if(v===2)shared.push({h,k,u:orders[h][k],v:orders[h][k+1]});}));
 for(let s of shared){if(ms.has(s.u)&&ms.has(s.v))connectors.push(s);
  for(let z=0;z<3;z++){let p=multi[z];if(s.u!==p&&s.v!==p)continue;local[z].push(s);
   let v=s.u===p?s.v:s.u;if(ms.has(v))continue;let closing=[...incidence[v]].find(i=>i!==s.h);
   if(!dirty.has(closing)){ext[z].push(s);let kk=s.u===p?s.k+1:s.k-1;
    if(kk>=0&&kk<owners[s.h].length){if(owners[s.h][kk]!==0)throw Error('external tail used');tails.add(s.h+':'+kk);tailEnds.add(s.h+':'+kk+':'+v);}}
  }
 }
 let b=0,md=0;const singles=new Set();
 owners.forEach((o,i)=>{if(dirty.has(i)){md+=o.filter(x=>!x).length;return;}if(o.includes(0))return;
  let d=shared.filter(s=>[s.u,s.v].some(v=>incidence[v].size===2&&incidence[v].has(i))).length;b+=d%2;
  let single=0;for(let v of [orders[i][0],orders[i].at(-1)]){let j=[...incidence[v]].find(j=>j!==i);if(v!==orders[j][0]&&v!==orders[j].at(-1)){singles.add(v);single++;if(!owners[j].some((x,k)=>!x&&(orders[j][k]===v||orders[j][k+1]===v)))throw Error('endpoint charge');}}
  if(!single&&d%2!==1)throw Error('parity exception');
 });
 let R=0;owners.forEach((o,i)=>o.forEach((v,k)=>{if(!v)R+=Number(!singles.has(orders[i][k]))+Number(!singles.has(orders[i][k+1]));}));
 let a=ext.reduce((s,x)=>s+x.length,0),h=connectors.length,c=dirty.size;
 if(b>a||3*r.m<n-c-b+md+R)throw Error('general counting');
 return {n,T:r.T,sh:r.sh,m:r.m,b,a,h,c,type,local:local.map(x=>x.length),external:ext.map(x=>x.length),
  md,R,tails:tails.size,tailEnds:tailEnds.size,margin:27-c-b-3*r.sh+md+R,
  externalMargin:27-c-a-3*r.sh+tails.size+tailEnds.size};
}
const seeds=JSON.parse(fs.readFileSync('analysis/out/add-linked-line.json','utf8')).optima;
let count=0,valid=0,by={},hist={},found=[];
for(let seed=0;seed<seeds.length;seed++){
 const L=seeds[seed].lines.map(l=>l.map(BigInt)),r0=geometry(L);
 const multi=r0.incidence.map((s,i)=>s.size===3?i:-1).filter(i=>i>=0);
 const dirty=new Set(multi.flatMap(p=>[...r0.incidence[p]]));
 for(let k=0;k<16;k++)if(!dirty.has(k))for(let z=0;z<r0.pts.length;z++){
  if(r0.incidence[z].has(k)||r0.incidence[z].size!==2||![...r0.incidence[z]].some(i=>dirty.has(i)))continue;
  for(let den of [1n,4n,16n,64n])for(let [da,db] of [[0n,0n],[1n,0n],[-1n,0n],[0n,1n],[0n,-1n]]){
   let a=L[k][0]*den+da,b=L[k][1]*den+db;if(!a&&!b)continue;
   let [x,y,d]=r0.pts[z],M=L.slice();M[k]=norm([a*d,b*d,-a*x-b*y]);
   const r=geometry(M);count++;const s=classify(M,r);if(!s)continue;valid++;
   let key=s.type+':'+s.T+':'+s.sh;hist[key]=(hist[key]||0)+1;
   if(!by[s.type]||s.T>by[s.type].stats.T){by[s.type]={stats:s,lines:serial(M)};console.log(JSON.stringify({seed,type:s.type,T:s.T,sh:s.sh,m:s.m,count}));}
   if(s.T>=72)found.push({seed,changedLine:k,targetVertex:z,stats:s,lines:serial(M)});
  }
 }
}
fs.writeFileSync('analysis/out/third-collapse.json',JSON.stringify({count,valid,by,hist,found},null,2));
console.log(JSON.stringify({count,valid,found:found.length,best:Object.fromEntries(Object.entries(by).map(([k,v])=>[k,v.stats.T]))}));
