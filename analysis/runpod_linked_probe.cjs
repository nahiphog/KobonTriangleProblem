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
// Appended to the archived BigInt geometry core by build_linked_probe.py.
function random(seed){let s=seed>>>0;return n=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;};}
function audit(L,r){
 if(!r||r.parallels||r.t3!==2||r.higher||r.covered!==5)return null;
 const {orders,owners,incidence}=r,n=L.length;
 const multi=incidence.map((s,i)=>s.size===3?i:-1).filter(i=>i>=0),[P,Q]=multi;
 const dirty=new Set([...incidence[P],...incidence[Q]]),M=[...incidence[P]].find(i=>incidence[Q].has(i));
 const shared=[],local=[[],[]],ext=[[],[]],tails=new Set(),tailEnds=new Set();
 owners.forEach((o,h)=>o.forEach((v,k)=>{if(v===2)shared.push({h,k,u:orders[h][k],v:orders[h][k+1]});}));
 let pq=false;
 for(let s of shared){for(let z=0;z<2;z++){let p=multi[z];if(s.u!==p&&s.v!==p)continue;local[z].push(s);let v=s.u===p?s.v:s.u;if(multi.includes(v)){pq=true;continue;}let closing=[...incidence[v]].find(i=>i!==s.h);if(!dirty.has(closing)){ext[z].push(s);let kk=s.u===p?s.k+1:s.k-1;if(kk>=0&&kk<owners[s.h].length){if(owners[s.h][kk]!==0)throw Error('external tail used');tails.add(s.h+':'+kk);tailEnds.add(s.h+':'+kk+':'+v);}}}}
 let b=0,md=0;const singles=new Set();
 owners.forEach((o,i)=>{if(dirty.has(i)){md+=o.filter(x=>!x).length;return;}if(o.includes(0))return;
  let d=shared.filter(s=>[s.u,s.v].some(v=>incidence[v].size===2&&incidence[v].has(i))).length;b+=d%2;
  let single=0;for(let v of [orders[i][0],orders[i].at(-1)]){let j=[...incidence[v]].find(j=>j!==i);if(v!==orders[j][0]&&v!==orders[j].at(-1)){singles.add(v);single++;if(!owners[j].some((x,k)=>!x&&(orders[j][k]===v||orders[j][k+1]===v)))throw Error('endpoint charge');}}
  if(!single&&d%2!==1)throw Error('parity exception');
 });
 let R=0;owners.forEach((o,i)=>o.forEach((v,k)=>{if(!v)R+=Number(!singles.has(orders[i][k]))+Number(!singles.has(orders[i][k+1]));}));
 let a=ext[0].length+ext[1].length,branch='at_most_three',fail=null;
 if(b>a||r.sh>4||local.some(x=>x.length>3)||3*r.m<n-5-b+md+R)fail='general counting';
 if(pq){if(local.some((s,i)=>s.length===3&&(ext[i].length||local[1-i].length>2)))fail='shared connector local';if(r.sh===4){branch='shared_connector';if(a>1)fail='external count';}}
 else {for(let z=0;z<2;z++)if(local[z].length===2){let [s,t]=local[z];if(s.h!==t.h||Math.abs(s.k-t.k)!==1)fail='opposite legs';}
  if(r.sh===4){if(ext.some(e=>e.length<1||e.length>2))fail='external range';if(a>=3){branch='external_legs_'+a;if(tails.size+tailEnds.size<a-1||md+R<b-1)fail='tail charge';}
   else{branch='extra_connector_charge';if(3*r.m<n-6)fail='extended charge';if(shared.some(s=>s.h===M))fail='connector shared edge';}}
 }
 if(3*(n*(n-2)-3*r.T)<n)fail='waste bound';
 return {n,T:r.T,sh:r.sh,m:r.m,b,external:a,branch,connector_shared:pq,connector_perfect:!owners[M].includes(0),forced_tail_segments:tails.size,forced_tail_incidences:tailEnds.size,fail};
}
function fresh(rng,n){let s=[];while(s.length<4){let x=rng(101)-50;if(x&&!s.includes(x))s.push(x);}let L=[[0,1,0],[s[0],1,0],[s[1],1,0],[s[2],1,-2*s[2]],[s[3],1,-2*s[3]]];while(L.length<n){let a=rng(61)-30,b=rng(61)-30;if(a||b)L.push([a,b,(rng(2)?1:-1)*(1+rng(500))]);}return L.map(l=>l.map(BigInt));}
function run(seed,seconds){let rng=random(seed),count=0,valid=0,start=Date.now(),hist={},by={},cur=null,cr=null,best=0;
 while(Date.now()-start<seconds*1000){let L;
  if(seed%2===0||!cur||count%300===0)L=fresh(rng,[6,8,10,16][rng(4)]);
  else{L=cur.slice();let k=5+rng(L.length-5),i=rng(L.length),j=rng(L.length);if(i===j||i===k||j===k)continue;
   let p=cr.pts[cr.pair[i][j]];if(!p)continue;let a=L[k][0],b=L[k][1];if(rng(3)===0){a=BigInt(rng(61)-30);b=BigInt(rng(61)-30);if(!a&&!b)continue;}
   let z=p[2],eps=BigInt(rng(2)?1:-1),den=BigInt(2+rng(31));let l=norm([a*z*den,b*z*den,(-a*p[0]-b*p[1])*den+eps*z]);if(l.some(x=>abs(x)>10n**12n))continue;L[k]=l;
  }
  let r=geometry(L);count++;let s=audit(L,r);if(!s)continue;valid++;hist[s.n+':'+s.branch]=(hist[s.n+':'+s.branch]||0)+1;
  let keys=[s.n+':'+s.branch,s.n+':maxT',s.n+':'+s.branch+':b'+s.b+':perfect'+s.connector_perfect];
  for(let key of keys)if(!by[key]||s.T>by[key].stats.T)by[key]={stats:s,lines:serial(L)};
  if(s.fail)return {seed,count,valid,hist,by,obstruction:{stats:s,lines:serial(L)}};
  best=Math.max(best,s.n===16?s.T:0);
  if(!cur||r.sh>cr.sh||(r.sh===cr.sh&&r.T>=cr.T)||rng(40)===0||count%300===0){cur=L;cr=r;}
 }
 return {seed,count,valid,best16:best,seconds:(Date.now()-start)/1000,hist,by};
}
if(!isMainThread)parentPort.postMessage(run(workerData.seed,workerData.seconds));
else if(process.argv.includes('--test'))console.log(JSON.stringify(run(20261212,2)));
else{
 const seconds=Number(process.env.PROBE_SECONDS||180),workers=Number(process.env.PROBE_WORKERS||8),out=process.env.PROBE_OUT||'/tmp/linked-result.json';
 const source=process.env.PROBE_SOURCE||fs.readFileSync(__filename,'utf8');let results=[];
 for(let i=0;i<workers;i++){let w=new Worker(source,{eval:true,workerData:{seed:20261212+i,seconds}});w.on('message',r=>{results.push(r);fs.writeFileSync(out,JSON.stringify({complete:results.length===workers,workers,seconds,results}));console.log(JSON.stringify({worker:i,count:r.count,valid:r.valid,obstruction:!!r.obstruction}));});w.on('error',e=>{console.error(e);process.exitCode=1;});}
}
