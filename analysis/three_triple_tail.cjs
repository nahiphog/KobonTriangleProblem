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
function fresh(rng,n,type){let L=[];const slope=()=>rng(61)-30;
 if(type===0){L=[[0,1,0]];for(let x=0;x<3;x++)for(let k=0;k<2;k++){let a=slope(),b=slope();L.push([a,b,-a*x]);}}
 if(type===1){L=[[0,1,0],[1,0,-1]];for(let [x,y,num] of [[0,0,2],[1,0,1],[1,1,2]])for(let k=0;k<num;k++){let a=slope(),b=slope();L.push([a,b,-a*x-b*y]);}}
 if(type===2){L=[[0,1,0],[1,0,0],[1,1,-1]];for(let [x,y] of [[0,0],[1,0],[0,1]]){let a=slope(),b=slope();L.push([a,b,-a*x-b*y]);}}
 while(L.length<n){let a=slope(),b=slope();L.push([a,b,(rng(2)?1:-1)*(1+rng(250))]);}
 if(L.some(l=>!l[0]&&!l[1]))return null;return L.map(l=>l.map(BigInt));
}
function run(seed,seconds){const rng=random(seed),start=Date.now(),hist={},by={};let count=0,valid=0,cur=null,cr=null,cs=null;
 function retain(L,s){let keys=[s.type+':maxT',s.type+':sh'+s.sh+':h'+s.h+':a'+s.a,s.type+':minMargin'];
  for(let key of keys){let old=by[key];let better=!old||(key.endsWith('minMargin')?s.externalMargin<old.stats.externalMargin:s.T>old.stats.T);if(better)by[key]={stats:s,lines:serial(L)};}}
 while(Date.now()-start<seconds*1000){let L;
  if(!cur||count%500===0||rng(4)===0){let n=[8,10,16][rng(3)];L=fresh(rng,n,rng(3));}
  else{L=cur.slice();let core=cs.type==='triangle'?6:7,k=core+rng(L.length-core);if(k>=L.length)continue;
   let a=BigInt(rng(61)-30),b=BigInt(rng(61)-30);if(!a&&!b)continue;L[k]=[a,b,BigInt((rng(2)?1:-1)*(1+rng(250)))];}
  if(!L)continue;let r=geometry(L);count++;let s=classify(L,r);if(!s)continue;valid++;
  let key=s.type+':sh'+s.sh+':h'+s.h+':a'+s.a;hist[key]=(hist[key]||0)+1;retain(L,s);
  if(!cs||s.sh>cs.sh||s.sh===cs.sh&&s.T>=cs.T||rng(30)===0||count%500===0){cur=L;cr=r;cs=s;}
  if(s.n===16&&s.T>72){return {seed,count,valid,hist,by,obstruction:{stats:s,lines:serial(L)}};}
 }
 return {seed,count,valid,seconds:(Date.now()-start)/1000,hist,by};
}
if(!isMainThread)parentPort.postMessage(run(workerData.seed,workerData.seconds));
else{
 const seconds=Number(process.env.PROBE_SECONDS||30),workers=Number(process.env.PROBE_WORKERS||1),out=process.env.PROBE_OUT||'analysis/out/three-triple-census.json';
 const source=process.env.PROBE_SOURCE||fs.readFileSync(__filename,'utf8');let results=[];
 for(let i=0;i<workers;i++){let w=new Worker(source,{eval:true,workerData:{seed:20261211+i,seconds}});w.on('message',r=>{results.push(r);fs.writeFileSync(out,JSON.stringify({complete:results.length===workers,workers,seconds,results},null,2));console.log(JSON.stringify({worker:i,count:r.count,valid:r.valid,obstruction:!!r.obstruction,types:Object.keys(r.by).length}));});w.on('error',e=>{console.error(e);process.exitCode=1;});}
}
