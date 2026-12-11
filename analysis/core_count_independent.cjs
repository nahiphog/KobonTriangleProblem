// Independent coverage count, using explicit unused-pair masks (two 32-bit words).
// No geometry, relaxation, ascending-block test, or C++ code is shared.
const fs=require('fs'),crypto=require('crypto');
const n=Number(process.argv[2]),target=Number(process.argv[3]),shard=Number(process.argv[4]||0),shards=Number(process.argv[5]||1),seconds=Number(process.argv[6]||0);
const destination=process.argv[7]||`analysis/out/core-count-${n}-${target}-${shard}.json`;
if(n<6||n>10||target<1||shard<0||shard>=shards)throw Error('invalid parameters');
let pairLo=Array.from({length:n},()=>Array(n).fill(0)),pairHi=Array.from({length:n},()=>Array(n).fill(0)),wireLo=Array(n).fill(0),wireHi=Array(n).fill(0),bit=0;
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++,bit++){
 let lo=bit<32?1<<bit:0,hi=bit>=32?1<<(bit-32):0;
 pairLo[i][j]=pairLo[j][i]=lo;pairHi[i][j]=pairHi[j][i]=hi;
 wireLo[i]|=lo;wireLo[j]|=lo;wireHi[i]|=hi;wireHi[j]|=hi;
}
const allLo=bit>=32?-1:(1<<bit)-1,allHi=bit>32?(1<<(bit-32))-1:0,allWires=(1<<n)-1;
const perm=Array.from({length:n},(_,i)=>i),word=[],triples=[];
let nodes=0,found=0,connected=0,prefix=0,stopped=false;
const hashing=n<=8&&shards===1,hash=hashing?crypto.createHash('sha256'):null,start=Date.now();
const count=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24;};
function connectedCore(){let lines=triples[0],seen=1;for(let pass=0;pass<target;pass++)for(let p=0;p<target;p++)if(triples[p]&lines){lines|=triples[p];seen|=1<<p;}return seen===(1<<target)-1;}
function dfs(lo,hi,covered,t,last){
 if(stopped)return;nodes++;
 if(seconds&&(nodes&65535)===0&&Date.now()-start>=seconds*1000){stopped=true;return;}
 if(word.length===6&&(prefix++%shards)!==shard)return;
 let need=target-t;
 if(count(lo)+count(hi)<3*need||n-count(covered)>3*need)return;
 if(!lo&&!hi){if(!need&&covered===allWires){found++;connected+=connectedCore();if(hash)hash.update(JSON.stringify(word)+'\n');}return;}
 for(let i=0;i<n;i++)if(!(covered&(1<<i))&&count(lo&wireLo[i])+count(hi&wireHi[i])<2)return;
 for(let m=2;m<=3;m++){
  if(m===3&&!need)continue;
  for(let g=0;g+m<=n;g++){
   if(g+m<=last)continue;
   let crossLo=0,crossHi=0,group=0;
   for(let i=g;i<g+m;i++){group|=1<<perm[i];for(let j=i+1;j<g+m;j++){crossLo|=pairLo[perm[i]][perm[j]];crossHi|=pairHi[perm[i]][perm[j]];}}
   if((lo&crossLo)!==crossLo||(hi&crossHi)!==crossHi)continue;
   word.push([g,m]);if(m===3)triples.push(group);
   let temp=perm[g];perm[g]=perm[g+m-1];perm[g+m-1]=temp;
   dfs(lo^crossLo,hi^crossHi,m===3?covered|group:covered,t+(m===3),g);
   temp=perm[g];perm[g]=perm[g+m-1];perm[g+m-1]=temp;
   word.pop();if(m===3)triples.pop();if(stopped)return;
  }
 }
}
dfs(allLo,allHi,0,0,-1);
const result={n,triple_points:target,shard,shards,nodes,cores:found,connected_cores:connected,complete:!stopped,seconds:(Date.now()-start)/1000,sha256:hash?hash.digest('hex'):null};
fs.writeFileSync(destination,JSON.stringify(result,null,2));console.log(JSON.stringify(result));
