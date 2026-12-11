function random(seed){let s=seed>>>0;return n=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;};}
function classify4(L,r){
 if(!r||r.parallels||r.higher||r.t3!==4)return null;
 const {orders,owners,incidence,pair,pts}=r,n=L.length;
 const multi=incidence.map((s,i)=>s.size===3?i:-1).filter(i=>i>=0),ms=new Set(multi);
 const dirty=new Set(multi.flatMap(p=>[...incidence[p]])),deg=[0,0,0,0],linepoints={};
 for(let z=0;z<4;z++)for(let h of incidence[multi[z]])(linepoints[h]??=[]).push(z);
 let edges=[];for(let z=0;z<4;z++)for(let t=z+1;t<4;t++)if([...incidence[multi[z]]].some(h=>incidence[multi[t]].has(h))){edges.push([z,t]);deg[z]++;deg[t]++;}
 const seen=new Set([0]);for(let pass=0;pass<4;pass++)for(let [z,t] of edges)if(seen.has(z)||seen.has(t)){seen.add(z);seen.add(t);}if(seen.size!==4)return null;
 let maxcol=Math.max(...Object.values(linepoints).map(x=>x.length)),type;
 if(maxcol===4)type='collinear4';
 else if(maxcol===3)type='collinear3_spokes'+(edges.length-3);
 else type=({'1,1,2,2':'path','1,1,1,3':'star','2,2,2,2':'cycle','1,2,2,3':'paw','2,2,3,3':'diamond','3,3,3,3':'K4'})[deg.slice().sort().join(',')];
 if(!type)throw Error('unclassified incidence');
 const shared=[],local=[0,0,0,0],hd=[0,0,0,0],ext=[0,0,0,0],safe=[0,0,0,0],tails=new Set(),tailEnds=new Set(),safeTails=new Set(),safeEnds=new Set();let h=0;
 owners.forEach((o,line)=>o.forEach((v,k)=>{if(v===2)shared.push({line,k,u:orders[line][k],v:orders[line][k+1]});}));
 for(let s of shared){if(ms.has(s.u)&&ms.has(s.v))h++;
  for(let z=0;z<4;z++){let p=multi[z];if(s.u!==p&&s.v!==p)continue;local[z]++;let v=s.u===p?s.v:s.u;
   if(ms.has(v)){hd[z]++;continue;}let closing=[...incidence[v]].find(i=>i!==s.line),isExt=!dirty.has(closing);
   let pv=orders[closing].indexOf(v),third=[orders[closing][pv-1],orders[closing][pv+1]];
   if(third.some(x=>x===undefined))throw Error('closing endpoint');
   let isSafe=third.every(x=>incidence[x].size===2);if(isExt){ext[z]++;if(!isSafe)throw Error('external unsafe');}if(isSafe)safe[z]++;
   let kk=s.u===p?s.k+1:s.k-1;
   if(isSafe&&kk>=0&&kk<owners[s.line].length){if(owners[s.line][kk]!==0)throw Error('safe tail used');let key=s.line+':'+kk;safeTails.add(key);safeEnds.add(key+':'+v);if(isExt){tails.add(key);tailEnds.add(key+':'+v);}}
  }
 }
 let b=0,md=0;const singles=new Set();
 owners.forEach((o,i)=>{if(dirty.has(i)){md+=o.filter(x=>!x).length;return;}if(o.includes(0))return;
  let d=shared.filter(s=>[s.u,s.v].some(v=>incidence[v].size===2&&incidence[v].has(i))).length;b+=d%2;
  let single=0;for(let v of [orders[i][0],orders[i].at(-1)]){let j=[...incidence[v]].find(j=>j!==i);if(v!==orders[j][0]&&v!==orders[j].at(-1)){singles.add(v);single++;if(!owners[j].some((x,k)=>!x&&(orders[j][k]===v||orders[j][k+1]===v)))throw Error('endpoint charge');}}
  if(!single&&d%2!==1)throw Error('parity exception');
 });
 let R=0;owners.forEach((o,i)=>o.forEach((v,k)=>{if(!v)R+=Number(!singles.has(orders[i][k]))+Number(!singles.has(orders[i][k+1]));}));
 let a=ext.reduce((s,x)=>s+x,0),c=dirty.size;
 if(b>a||3*r.m<n-c-b+md+R)throw Error('general counting');
 return {n,T:r.T,s:r.sh,m:r.m,b,a,h,c,type,local,hd,external:ext,safe,md,R,
  tails:tails.size,tailEnds:tailEnds.size,safeTails:safeTails.size,safeEnds:safeEnds.size,
  margin:36-c-b-3*r.sh+md+R,externalMargin:36-c-a-3*r.sh+tails.size+tailEnds.size,
  safeMargin:36-c-a-3*r.sh+safeTails.size+safeEnds.size};
}
function fresh4(rng,n,type){let P,edges=[],L=[],deg=[0,0,0,0];
 if(type<6){P=[[0,0,1],[6,0,1],[1,5,1],[rng(17)-6,rng(17)-6,1]].map(p=>p.map(BigInt));
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)for(let k=j+1;k<4;k++){let line=cross(P[i],P[j]);if(!line||dot(line,P[k])===0n)return null;}
  edges=[[[0,1],[1,2],[2,3]],[[0,1],[0,2],[0,3]],[[0,1],[1,2],[2,3],[3,0]],[[0,1],[1,2],[2,0],[2,3]],[[0,1],[0,2],[0,3],[1,2],[1,3]],[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]][type];
 }else if(type<9){P=[[0,0,1],[1,0,1],[2,0,1],[rng(7)-2,1+rng(5),1]].map(p=>p.map(BigInt));L=[[0n,1n,0n]];deg=[1,1,1,0];let ids=[0,1,2].sort(()=>rng(3)-1);edges=ids.slice(0,type-5).map(i=>[i,3]);}
 else{P=[[0,0,1],[1,0,1],[2,0,1],[3,0,1]].map(p=>p.map(BigInt));L=[[0n,1n,0n]];deg=[1,1,1,1];}
 for(let [i,j]of edges){L.push(cross(P[i],P[j]));deg[i]++;deg[j]++;}
 for(let i=0;i<4;i++)for(let k=deg[i];k<3;k++){let a=BigInt(rng(81)-40),b=BigInt(rng(81)-40);if(!a&&!b)return null;L.push(norm([a,b,-a*P[i][0]-b*P[i][1]]));}
 while(L.length<n){let a=BigInt(rng(81)-40),b=BigInt(rng(81)-40);if(!a&&!b)continue;L.push([a,b,BigInt((rng(2)?1:-1)*(1+rng(500)))]);}
 return L;
}
function run(seed,seconds){const rng=random(seed),start=Date.now(),hist={},by={};let count=0,valid=0,cur=null,cs=null;
 function retain(L,s){let keys=[s.type+':maxT',s.type+':s'+s.s+':h'+s.h+':a'+s.a,s.type+':minMargin',s.type+':minSafe'];
  for(let key of keys){let old=by[key];let better=!old||(key.endsWith('minMargin')?s.margin<old.stats.margin:key.endsWith('minSafe')?s.safeMargin<old.stats.safeMargin:s.T>old.stats.T);if(better)by[key]={stats:s,lines:serial(L)};}}
 while(Date.now()-start<seconds*1000){let L;
  if(!cur||count%500===0||rng(4)===0)L=fresh4(rng,[10,16][rng(2)],rng(10));
  else{L=cur.slice();let k=cs.c+rng(L.length-cs.c),a=BigInt(rng(81)-40),b=BigInt(rng(81)-40);if(!a&&!b)continue;L[k]=[a,b,BigInt((rng(2)?1:-1)*(1+rng(500)))];}
  if(!L)continue;let r=geometry(L);count++;let s=classify4(L,r);if(!s)continue;valid++;
  let key=s.type+':s'+s.s+':h'+s.h+':a'+s.a;hist[key]=(hist[key]||0)+1;retain(L,s);
  if(!cs||s.s>cs.s||s.s===cs.s&&s.T>=cs.T||rng(30)===0||count%500===0){cur=L;cs=s;}
  if(s.n===16&&s.T>72)return {seed,count,valid,hist,by,obstruction:{stats:s,lines:serial(L)}};
 }
 return {seed,count,valid,seconds:(Date.now()-start)/1000,hist,by};
}
if(!isMainThread)parentPort.postMessage(run(workerData.seed,workerData.seconds));
else{
 const seconds=Number(process.env.PROBE_SECONDS||30),workers=Number(process.env.PROBE_WORKERS||1),out=process.env.PROBE_OUT||'analysis/out/four-triple-census.json';
 const source=process.env.PROBE_SOURCE||fs.readFileSync(__filename,'utf8');let results=[];
 for(let i=0;i<workers;i++){let w=new Worker(source,{eval:true,workerData:{seed:20261212+i,seconds}});w.on('message',r=>{results.push(r);fs.writeFileSync(out,JSON.stringify({complete:results.length===workers,workers,seconds,results},null,2));console.log(JSON.stringify({worker:i,count:r.count,valid:r.valid,obstruction:!!r.obstruction,types:Object.keys(r.by).length}));});w.on('error',e=>{console.error(e);process.exitCode=1;});}
}
