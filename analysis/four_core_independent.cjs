// Independent enumerator: explicit unused pair masks and covered-wire masks.
// Unlike the C++ generator, admissibility is tested against pair masks, not
// ascending blocks; vertices are checked again as they are emitted.
const fs=require('fs'),crypto=require('crypto');
const n=Number(process.argv[2]);if(n<6||n>8)throw Error('n=6..8 required');
const destination=process.argv[3]||`analysis/out/four-core-${n}.independent.json`;
let pair=Array.from({length:n},()=>Array(n).fill(0)),wire=Array(n).fill(0),bit=0;
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let b=1<<bit++;pair[i][j]=pair[j][i]=b;wire[i]|=b;wire[j]|=b;}
const all=(1<<bit)-1,allWires=(1<<n)-1,perm=Array.from({length:n},(_,i)=>i),word=[];
let nodes=0,found=0;const hash=crypto.createHash('sha256'),start=Date.now();
const count=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24;};
function dfs(unused,covered,t,last){
 nodes++;let need=4-t;
 if(count(unused)<3*need||n-count(covered)>3*need)return;
 if(!unused){if(!need&&covered===allWires){found++;hash.update(JSON.stringify(word)+'\n');}return;}
 for(let i=0;i<n;i++)if(!(covered&(1<<i))&&count(unused&wire[i])<2)return;
 for(let m=2;m<=3;m++){
  if(m===3&&!need)continue;
  for(let g=0;g+m<=n;g++){
   if(g+m<=last)continue;
   let crossing=0,newcovered=covered;
   for(let i=g;i<g+m;i++){if(m===3)newcovered|=1<<perm[i];for(let j=i+1;j<g+m;j++)crossing|=pair[perm[i]][perm[j]];}
   if((unused&crossing)!==crossing)continue;
   word.push([g,m]);let temp=perm[g];perm[g]=perm[g+m-1];perm[g+m-1]=temp;
   dfs(unused^crossing,newcovered,t+(m===3),g);
   temp=perm[g];perm[g]=perm[g+m-1];perm[g+m-1]=temp;word.pop();
  }
 }
}
dfs(all,0,0,-1);
const result={n,nodes,cores:found,complete:true,seconds:(Date.now()-start)/1000,sha256:hash.digest('hex')};
fs.writeFileSync(destination,JSON.stringify(result,null,2));console.log(JSON.stringify(result));
