// Start an independent counter as each corresponding C++ shard finishes.
const fs=require('fs'),cp=require('child_process'),crypto=require('crypto');
const base='/tmp/kobon-core',source=process.env.COUNT_SOURCE;
fs.writeFileSync(base+'/independent.cjs',source);
const sourceSHA256=crypto.createHash('sha256').update(source).digest('hex');
const started=new Date().toISOString(),launched=new Set(),results=[];
const timer=setInterval(()=>{
 for(let i=0;i<16;i++){
  if(launched.has(i))continue;
  let original;try{original=JSON.parse(fs.readFileSync(base+`/worker-${i}.out`,'utf8').trim());}catch(e){continue;}
  launched.add(i);
  const fd=fs.openSync(base+`/independent-${i}.log`,'w');
  const child=cp.spawn(process.execPath,[base+'/independent.cjs','9','5',String(i),'16','1800',base+`/independent-${i}.json`],{stdio:['ignore',fd,fd]});fs.closeSync(fd);
  child.on('close',(code,signal)=>{
   let summary=null,error=null;try{summary=JSON.parse(fs.readFileSync(base+`/independent-${i}.json`));}catch(e){error=String(e);}
   const matches=!!summary&&summary.complete&&original.complete&&summary.nodes===original.nodes&&summary.cores===original.cores&&summary.connected_cores===original.cores-original.disconnected_cores;
   results.push({worker:i,code,signal,summary,matches,error});
   const record={started,finished:new Date().toISOString(),sourceSHA256,workers:16,complete:results.length===16,results};
   fs.writeFileSync(base+'/independent-results.json',JSON.stringify(record,null,2));
   console.log(JSON.stringify({worker:i,code,matches,error,summary}));
   if(results.length===16)clearInterval(timer);
  });
  console.log(JSON.stringify({launched:i,utc:new Date().toISOString()}));
 }
},2000);
