// Exact random allowable sequences for structural stress tests, not exhaustive.
const fs=require('fs');
const n=+process.argv[2],target=+(process.argv[5]||((n+3)/2)),wanted=+(process.argv[3]||10000),path=process.argv[4];
let state=123456789+n;function rand(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296;}
const output=fs.openSync(path,'w');let accepted=0,attempted=0;
for(;attempted<1000000&&accepted<wanted;attempted++){
 let perm=Array.from({length:n},(_,i)=>i),dirty=Array(n).fill(0),word=[],triples=[],used=0;
 for(let step=0;step<n*(n-1)/2;step++){
  let moves=[],best=-1;
  if(used<target)for(let g=0;g+2<n;g++)if(perm[g]<perm[g+1]&&perm[g+1]<perm[g+2]){
   let fresh=+!dirty[perm[g]]+ +!dirty[perm[g+1]]+ +!dirty[perm[g+2]];
   if(fresh>best){moves=[];best=fresh;}if(fresh===best)moves.push([g,3]);
  }
  if(!moves.length||rand()<0.3){moves=[];for(let g=0;g+1<n;g++)if(perm[g]<perm[g+1])moves.push([g,2]);}
  if(!moves.length)break;
  let [g,m]=moves[Math.floor(rand()*moves.length)];
  if(m===3){let mask=0;for(let j=g;j<g+3;j++){dirty[perm[j]]++;mask|=1<<perm[j];}triples.push(mask);used++;}
  [perm[g],perm[g+m-1]]=[perm[g+m-1],perm[g]];word.push([g,m]);
 }
 if(used!==target||dirty.some(x=>!x)||perm.some((x,i)=>x!==n-1-i))continue;
 let lines=triples[0],seen=1;
 for(let pass=0;pass<target;pass++)for(let p=0;p<target;p++)if(lines&triples[p]){lines|=triples[p];seen|=1<<p;}
 if(seen!==(1<<target)-1)continue;
 fs.writeSync(output,JSON.stringify(word)+'\n');accepted++;
}
fs.closeSync(output);const result={n,target,attempted,accepted,exhaustive:false,seed:123456789+n};
fs.writeFileSync(path+'.metadata.json',JSON.stringify(result,null,2));console.log(JSON.stringify(result));
