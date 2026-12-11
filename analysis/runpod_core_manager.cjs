// Ephemeral Runpod manager: install compiler, compile, run all exhaustive shards.
const fs=require('fs'),cp=require('child_process'),crypto=require('crypto');
const started=new Date().toISOString(),base='/tmp/kobon-core';fs.mkdirSync(base,{recursive:true});
fs.writeFileSync(base+'/kernel.cpp',process.env.KERNEL_SOURCE);
const sourceSHA256=crypto.createHash('sha256').update(process.env.KERNEL_SOURCE).digest('hex');
function step(command,args){const r=cp.spawnSync(command,args,{stdio:'inherit',env:{...process.env,DEBIAN_FRONTEND:'noninteractive'}});if(r.status!==0)throw Error(command+' failed '+r.status);}
step('apt-get',['update']);step('apt-get',['install','-y','--no-install-recommends','g++']);
step('g++',['-O3','-std=c++17','-o',base+'/kernel',base+'/kernel.cpp']);
const workers=16,results=[],searchStarted=new Date().toISOString();
fs.writeFileSync(base+'/status.json',JSON.stringify({started,searchStarted,sourceSHA256,workers,complete:false}));
for(let i=0;i<workers;i++){
 const stdout=fs.openSync(base+`/worker-${i}.out`,'w'),stderr=fs.openSync(base+`/worker-${i}.log`,'w');
 const child=cp.spawn(base+'/kernel',['9',base+`/worker-${i}.worst.jsonl`,'0','5',String(i),String(workers),'1800','1'],{stdio:['ignore',stdout,stderr]});
 fs.closeSync(stdout);fs.closeSync(stderr);
 child.on('close',(code,signal)=>{
  let summary=null,error=null;try{summary=JSON.parse(fs.readFileSync(base+`/worker-${i}.out`,'utf8').trim());}catch(e){error=String(e);}
  let worst=[];try{worst=fs.readFileSync(base+`/worker-${i}.worst.jsonl`,'utf8').trim().split('\n').filter(Boolean).map(JSON.parse);}catch(e){error=String(e);}
  results.push({worker:i,code,signal,summary,worst,error});
  const record={started,searchStarted,finished:new Date().toISOString(),sourceSHA256,workers,complete:results.length===workers,results};
  fs.writeFileSync(base+'/results.json',JSON.stringify(record,null,2));
  console.log(JSON.stringify({worker:i,code,summary,error}));
 });
 child.on('error',error=>console.error(JSON.stringify({worker:i,error:String(error)})));
}
