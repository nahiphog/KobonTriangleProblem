// Bounded exact enumeration plus independent coverage checks. No credentials.
const fs=require('fs'),cp=require('child_process'),crypto=require('crypto');
const base='/tmp/kobon-extended',mode=process.argv[2],deadline=Date.parse('2026-12-10T22:15:00Z');
if(!['seven','dense','hybrid'].includes(mode))throw Error('invalid mode');
fs.mkdirSync(base,{recursive:true});
const tasks=[],results=[],cancelled=[],started=new Date().toISOString();let active=0;
const workers=16;
for(const target of mode==='seven'?[7]:mode==='hybrid'?[12,11,10,9,8,7]:[12,11,10,9,8])for(let shard=0;shard<workers;shard++)tasks.push({n:10,target,shard,shards:workers});
const planned=tasks.length;
const hashes=Object.fromEntries(['kernel.cpp','core_nauty.hpp','independent.cjs','manager.cjs'].map(f=>[f,crypto.createHash('sha256').update(fs.readFileSync(base+'/'+f)).digest('hex')]));
function save(){const finished=results.length+cancelled.length===planned;fs.writeFileSync(base+'/results.json',JSON.stringify({mode,started,updated:new Date().toISOString(),deadline:new Date(deadline).toISOString(),planned,finished,exhaustive:finished&&!cancelled.length&&results.every(r=>r.matches),active,pending:tasks.length,hashes,cancelled,results},null,2));}
function run(command,args,out,err,done){
 const stdout=fs.openSync(out,'w'),stderr=fs.openSync(err,'w');
 const child=cp.spawn(command,args,{stdio:['ignore',stdout,stderr]});fs.closeSync(stdout);fs.closeSync(stderr);
 const timer=setTimeout(()=>child.kill('SIGTERM'),Math.max(1,deadline-Date.now()));
 child.on('close',(code,signal)=>{clearTimeout(timer);done(code,signal);});
}
function launch(){
 if(Date.now()>=deadline){cancelled.push(...tasks.splice(0));save();return;}
 while(active<workers&&tasks.length){
  const task=tasks.shift(),out=base+`/${task.n}-${task.target}-${task.shard}`;active++;
  const searchSeconds=task.target===7?3600:task.target>=10?1200:900,countSeconds=task.target===7?900:600;
  run(base+'/kernel',[String(task.n),out+'.worst.jsonl','0',String(task.target),String(task.shard),String(workers),String(searchSeconds),'1'],out+'.out',out+'.log',(code,signal)=>{
   let summary=null,error=null,worst=[];
   try{summary=JSON.parse(fs.readFileSync(out+'.out','utf8').trim());worst=fs.readFileSync(out+'.worst.jsonl','utf8').trim().split('\n').filter(Boolean).map(JSON.parse);}catch(e){error=String(e);}
   const finish=(independent,checkCode,checkSignal)=>{
    const agreement=!!summary&&!!independent&&summary.nodes===independent.nodes&&summary.cores===independent.cores&&summary.cores-summary.disconnected_cores===independent.connected_cores;
    const matches=agreement&&summary.complete&&independent.complete;
    results.push({task,code,signal,checkCode,checkSignal,summary,independent,prefixCountAgreement:agreement,matches,worst,error});active--;save();
    console.log(JSON.stringify({task,matches,complete:summary?.complete,minimum:summary?.minimum,cores:summary?.cores,error}));launch();
   };
   if(Date.now()>=deadline){finish(null,null,'deadline');return;}
   run(process.execPath,[base+'/independent.cjs',String(task.n),String(task.target),String(task.shard),String(workers),String(countSeconds),out+'.independent.json'],out+'.independent.out',out+'.independent.log',(checkCode,checkSignal)=>{
    let independent=null;try{independent=JSON.parse(fs.readFileSync(out+'.independent.json'));}catch(e){error=String(e);}
    finish(independent,checkCode,checkSignal);
   });
  });
 }
 save();
}
launch();
