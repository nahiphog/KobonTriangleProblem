from pathlib import Path
p = Path(__file__).resolve().parent
core = (p/'runpod_exact_probe.cjs').read_text().split('function compact(r)')[0]
core = core.replace('bad,pair,pts};', 'bad,pair,pts,orders,owners,incidence};')
(p/'three_triple_probe.cjs').write_text(core+(p/'three_triple_tail.cjs').read_text())
(p/'add_multiple_line.cjs').write_text(core+(p/'add_multiple_line_tail.cjs').read_text())
classification=(p/'three_triple_tail.cjs').read_text().split('function fresh')[0]
(p/'third_collapse.cjs').write_text(core+classification+(p/'third_collapse_tail.cjs').read_text())
all_three=(p/'three_triple_tail.cjs').read_text()
all_three=all_three.replace(" if(joins.length<2)return null;", "")
all_three=all_three.replace("const type=joins.length===2?", "const type=joins.length===0?'separated':joins.length===1?'pair_isolated':joins.length===2?")
all_three=all_three.replace(" while(L.length<n)", " if(type===3){L=[[0,1,0]];for(let [x,y,num] of [[0,0,2],[1,0,2],[0,2,3]])for(let k=0;k<num;k++){let a=slope(),b=slope();L.push([a,b,-a*x-b*y]);}}\n if(type===4){for(let [x,y] of [[0,0],[1,0],[0,1]])for(let k=0;k<3;k++){let a=slope(),b=slope();L.push([a,b,-a*x-b*y]);}}\n while(L.length<n)")
all_three=all_three.replace("let n=[8,10,16][rng(3)];L=fresh(rng,n,rng(3));", "let n=[10,16][rng(2)];L=fresh(rng,n,rng(5));")
all_three=all_three.replace("let core=cs.type==='triangle'?6:7", "let core=cs.type==='triangle'?6:cs.type==='pair_isolated'?8:cs.type==='separated'?9:7")
all_three=all_three.replace("out/three-triple-census.json", "out/all-three-census.json")
(p/'all_three_probe.cjs').write_text(core+all_three)
