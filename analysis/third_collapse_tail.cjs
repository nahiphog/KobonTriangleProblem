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
