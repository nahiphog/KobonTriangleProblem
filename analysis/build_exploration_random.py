"""Randomize DFS traversal for diverse exact prefixes, never for a proof count."""
from pathlib import Path
p=Path(__file__).parent
s=(p/'exploration_core_enum.cpp').read_text()
s=s.replace('#include <vector>','#include <vector>\n#include <random>')
s=s.replace('int n, target=4','mt19937_64 rng;\nint n, target=4')
s=s.replace('  for(int m=2;m<=3;++m){\n    if(m==3 && !need)continue;\n    for(int g=max(0,previous-m+1);g+m<=n;++g){',
'''  vector<pair<int,int>> moves;
  for(int m=2;m<=3;++m){
    if(m==3 && !need)continue;
    for(int g=max(0,previous-m+1);g+m<=n;++g)moves.emplace_back(g,m);
  }
  shuffle(moves.begin(),moves.end(),rng);
  auto priority=[&](pair<int,int> move){auto [g,m]=move;if(m==2)return 0;int fresh=0;for(int j=g;j<g+m;++j)fresh+=!dirty[perm[j]];return 10+fresh;};
  stable_sort(moves.begin(),moves.end(),[&](auto a,auto b){return priority(a)>priority(b);});
  for(auto [g,m]:moves){''')
s=s.replace('      if(stopped)return;\n    }\n  }\n}', '      if(stopped)return;\n  }\n}')
s=s.replace('  out.open(argv[2]);','  rng.seed(argc>5?strtoull(argv[5],nullptr,10):42);\n  out.open(argv[2]);')
(p/'exploration_random_enum.cpp').write_text(s)
