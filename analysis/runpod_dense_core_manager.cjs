// Exhaustive dense cores, with independent coverage verification for every shard.
const fs=require('fs'),cp=require('child_process'),crypto=require('crypto');
const base='/tmp/kobon-dense';fs.mkdirSync(base,{recursive:true});
const started=new Date().toISOString(),tasks=[],results=[];
for(let target=6;target<=10;target++)for(let shard=0;shard<16;shard++)tasks.push({n:9,target,shard,shards:16});
let active=0;
const sourceSHA256=crypto.createHash('sha256').update(fs.readFileSync('/tmp/kobon-core/kernel.cpp')).digest('hex');
function save(){fs.writeFileSync(base+'/results.json',JSON.stringify({started,updated:new Date().toISOString(),sourceSHA256,complete:results.length===80,active,pending:tasks.length,results},null,2));}
function launch(){
 while(active<16&&tasks.length){
  const task=tasks.shift(),name=`${task.n}-${task.target}-${task.shard}`,out=base+'/'+name;active++;
  const stdout=fs.openSync(out+'.out','w'),stderr=fs.openSync(out+'.log','w');
  const child=cp.spawn('/tmp/kobon-core/kernel',[String(task.n),out+'.worst.jsonl','0',String(task.target),String(task.shard),'16','1800','1'],{stdio:['ignore',stdout,stderr]});fs.closeSync(stdout);fs.closeSync(stderr);
  child.on('close',(code,signal)=>{
   let summary=null,error=null,worst=[];
   try{summary=JSON.parse(fs.readFileSync(out+'.out','utf8').trim());worst=fs.readFileSync(out+'.worst.jsonl','utf8').trim().split('\n').filter(Boolean).map(JSON.parse);}catch(e){error=String(e);}
   const fd=fs.openSync(out+'.independent.log','w');
   const check=cp.spawn(process.execPath,['/tmp/kobon-core/independent.cjs',String(task.n),String(task.target),String(task.shard),'16','1800',out+'.independent.json'],{stdio:['ignore',fd,fd]});fs.closeSync(fd);
   check.on('close',(checkCode,checkSignal)=>{
    let independent=null;try{independent=JSON.parse(fs.readFileSync(out+'.independent.json'));}catch(e){error=String(e);}
    const matches=!!summary&&!!independent&&summary.complete&&independent.complete&&summary.nodes===independent.nodes&&summary.cores===independent.cores&&summary.cores-summary.disconnected_cores===independent.connected_cores;
    results.push({task,code,signal,checkCode,checkSignal,summary,independent,matches,worst,error});active--;save();
    console.log(JSON.stringify({task,matches,minimum:summary?.minimum,cores:summary?.cores,error}));launch();
   });
  });
 }
 save();
}
launch();
