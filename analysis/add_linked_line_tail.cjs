const core=BASE.slice(0,15), r0=geometry(core,true);
let count=0,valid=0,best=-1,hist={},records={},optima=[];
for(let i=0;i<r0.pts.length;i++)for(let j=i+1;j<r0.pts.length;j++){
 const l=cross(r0.pts[i],r0.pts[j]);if(!l||!l[0]&&!l[1])continue;
 let L=[...core,l],r=geometry(L);count++;
 if(!r||r.parallels||r.t3!==2||r.higher||r.covered!==5)continue;
 valid++;hist[r.T]=(hist[r.T]||0)+1;
 if(r.T>best){best=r.T;console.log(JSON.stringify({best,sh:r.sh,m:r.m,count}));}
 if(!records[r.sh]||r.T>records[r.sh].T)records[r.sh]={T:r.T,sh:r.sh,m:r.m,lines:serial(L)};
 if(r.T===72)optima.push({T:r.T,sh:r.sh,m:r.m,lines:serial(L)});
}
const out={baseT:r0.T,count,valid,best,hist,records,optima};
fs.writeFileSync('analysis/out/add-linked-line.json',JSON.stringify(out,null,2));
console.log(JSON.stringify({baseT:r0.T,count,valid,best,hist}));
