const core=BASE.slice(0,15),r0=geometry(core,true),seen=new Set();
let count=0,valid=0,by={},hist={};
for(let i=0;i<r0.pts.length;i++)for(let j=i+1;j<r0.pts.length;j++){
 let l=cross(r0.pts[i],r0.pts[j]);if(!l||!l[0]&&!l[1]||seen.has(l.join(',')))continue;seen.add(l.join(','));
 let L=[...core,l],r=geometry(L);count++;if(!r||r.parallels||r.higher)continue;valid++;
 let key=r.t3+':'+r.T;hist[key]=(hist[key]||0)+1;
 if(!by[r.t3]||r.T>by[r.t3].T)by[r.t3]={T:r.T,t3:r.t3,sh:r.sh,m:r.m,lines:serial(L)};
}
fs.writeFileSync('analysis/out/add-multiple-line.json',JSON.stringify({count,valid,by,hist},null,2));
console.log(JSON.stringify({count,valid,best:Object.fromEntries(Object.entries(by).map(([k,r])=>[k,{T:r.T,sh:r.sh,m:r.m}]))}));
