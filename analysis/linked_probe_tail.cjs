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
