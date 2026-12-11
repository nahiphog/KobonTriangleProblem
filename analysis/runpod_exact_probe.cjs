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
 return {T:tri.length,E,m,sh,t3,higher,parallels,covered:covered.size,perfectClean,singleClean,bad,pair,pts};
}
function compact(r){let {pair,pts,...s}=r;return s;}
function random(seed){let s=seed>>>0;return n=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;};}
function mutate(L,r,rng){let n=L.length,k=rng(n),i=rng(n),j=rng(n);if(i===j||i===k||j===k)return null;let id=r.pair[i][j];if(id<0)return null;let [x,y,z]=r.pts[id];let a=L[k][0],b=L[k][1];if(rng(4)===0){a=BigInt(rng(201)-100);b=BigInt(rng(201)-100);if(!a&&!b)return null;}
 let v=norm([a*z,b*z,-a*x-b*y]);if(v.some(x=>abs(x)>10n**18n))return null;let M=L.slice();M[k]=v;return M;
}
function run(seed,seconds,limit=Infinity){let rng=random(seed),cur=BASE,cr=geometry(cur),start=Date.now(),count=0,reject=0,by={},witness=null,parityCount=0,best=72;
 while(Date.now()-start<seconds*1000&&count<limit){let M=mutate(cur,cr,rng);if(!M){reject++;continue;}let r=geometry(M);if(!r){reject++;continue;}count++;
  if(r.parallels===0&&r.higher===0){let key=String(r.t3),old=by[key];if(!old||r.T>old.stats.T||(r.T===old.stats.T&&r.sh>old.stats.sh))by[key]={stats:compact(r),lines:serial(M)};
   if(r.bad.length){parityCount++;if(!witness||r.T>witness.stats.T)witness={stats:compact(r),lines:serial(M)};}
   if(r.t3===1&&r.sh>2)throw Error('isolated sharing counterexample '+JSON.stringify(serial(M)));
  }
  if(r.T>best)best=r.T;
  if(r.T>=cr.T||rng(50)===0){cur=M;cr=r;}
  if(count%500===0||cr.T<60){cur=BASE;cr=geometry(cur);}
 }
 return {seed,count,reject,seconds:(Date.now()-start)/1000,best,parityCount,witness,by};
}
if(!isMainThread){parentPort.postMessage(run(workerData.seed,workerData.seconds));}
else if(process.argv.includes('--verify')){
 const data=JSON.parse(fs.readFileSync(process.argv.at(-1),'utf8'));let checked=0;
 for(const worker of data.results)for(const record of [worker.witness,...Object.values(worker.by)].filter(Boolean)){
  const r=geometry(record.lines.map(l=>l.map(BigInt)),true);
  if(JSON.stringify(compact(r))!==JSON.stringify(record.stats))throw Error('saved witness mismatch');checked++;
 }console.log(JSON.stringify({verifiedRecords:checked,independentInteriorCounter:true}));
}
else if(process.argv.includes('--test')){
 let base=geometry(BASE,true);if(base.T!==72||base.m!==8||base.sh!==0)throw Error('72 certificate');
 let small=geometry([[0,1,0],[1,0,0],[1,-1,1],[1,1,-1]].map(l=>l.map(BigInt)),true);
 if(small.T!==2||!small.bad.includes(0))throw Error('parity regression');
 let rng=random(42),n=0;while(n<100){let L=mutate(BASE,base,rng);if(L&&geometry(L,true))n++;}
 console.log(JSON.stringify({tests:'passed',crossChecked:n,base:compact(base),parityCounterexample:compact(small),pilot:run(123,3,100)}));
}else{
 const seconds=Number(process.env.PROBE_SECONDS||180),workers=Number(process.env.PROBE_WORKERS||8),out=process.env.PROBE_OUT||'/tmp/kobon-result.json';
 const source=process.env.PROBE_SOURCE||fs.readFileSync(__filename,'utf8');let results=[];
 for(let i=0;i<workers;i++){let w=new Worker(source,{eval:true,workerData:{seed:20261210+i*1009,seconds}});w.on('message',r=>{results.push(r);fs.writeFileSync(out,JSON.stringify({complete:results.length===workers,workers,seconds,results},null,2));console.log(JSON.stringify({worker:i,count:r.count,best:r.best,parityCount:r.parityCount}));});w.on('error',e=>{console.error(e);process.exitCode=1;});}
}
