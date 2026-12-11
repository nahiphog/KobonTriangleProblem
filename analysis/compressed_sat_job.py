"""Run a bounded SAT experiment with a streamed compressed DRAT proof."""
import json,os,subprocess,sys,time
from pathlib import Path
ROOT=Path('/tmp/kobon-sat');name=sys.argv[1];seconds=int(sys.argv[2]);source=sys.argv[3]
fifo=ROOT/(name+'.fifo');os.mkfifo(fifo)
with (ROOT/(name+'.drat.gz')).open('wb') as compressed:
    # The shell only opens the FIFO; gzip is separately awaited after CaDiCaL.
    zipper=subprocess.Popen(['sh','-c','exec gzip -1 < "$1"','sh',str(fifo)],stdout=compressed,stderr=subprocess.PIPE)
    with (ROOT/(name+'.log')).open('w') as log:
        solver=subprocess.Popen(['cadical','--sat','-t',str(seconds),'-w',str(ROOT/(name+'.model')),str(ROOT/source),str(fifo)],stdout=log,stderr=log)
        stopped=None;start=time.time()
        while solver.poll() is None:
            if time.time()-start>seconds+15:stopped='wall deadline'
            if (ROOT/(name+'.drat.gz')).stat().st_size>500_000_000:stopped='compressed proof cap'
            stat=os.statvfs(ROOT)
            if stat.f_bavail*stat.f_frsize<500_000_000:stopped='disk reserve'
            if stopped:solver.terminate();break
            time.sleep(2)
        try:code=solver.wait(timeout=10)
        except subprocess.TimeoutExpired:solver.kill();code=solver.wait()
    zipper_code=zipper.wait(timeout=15)
result=dict(name=name,solver_exit=code,gzip_exit=zipper_code,stopped=stopped,seconds=time.time()-start,
            status='SAT' if code==10 else 'UNSAT_unchecked' if code==20 else 'UNKNOWN',
            compressed_proof_bytes=(ROOT/(name+'.drat.gz')).stat().st_size)
(ROOT/(name+'.result.json')).write_text(json.dumps(result));print(json.dumps(result))
