// Optional exact canonical cache keys for the local-choice incidence graph.
// Requires libnauty; this changes cache reuse, never the minimization problem.
#include <nauty/nauty.h>

static string canonical_kernel_key(const Kernel& k){
  int T=k.choices.size(),S=0;
  for(auto& row:k.choices)for(auto ch:row)S+=ch.a==1;
  int double_base=T+S,edge_base=double_base+T,N=edge_base+k.edges;
  int m=SETWORDSNEEDED(N);
  vector<graph> graph_data(N*m),canonical(N*m);
  vector<int> lab(N),ptn(N,1),orbits(N),inverse(N);
  for(int i=0;i<N;++i)lab[i]=i;
  ptn[T-1]=ptn[T+S-1]=ptn[edge_base-1]=ptn[N-1]=0;
  EMPTYGRAPH(graph_data.data(),m,N);
  int next_single=T;
  for(int p=0;p<T;++p)for(auto ch:k.choices[p]){
    if(!ch.a)continue;
    int v=ch.a==1?next_single++:double_base+p;
    ADDONEEDGE(graph_data.data(),p,v,m);
    for(int e=0;e<k.edges;++e)if(ch.killed&(Mask(1)<<e))
      ADDONEEDGE(graph_data.data(),v,edge_base+e,m);
  }
  DEFAULTOPTIONS_GRAPH(options);
  options.getcanon=TRUE;options.defaultptn=FALSE;
  statsblk stats;
  nauty_check(WORDSIZE,m,N,NAUTYVERSIONID);
  densenauty(graph_data.data(),lab.data(),ptn.data(),orbits.data(),&options,&stats,m,N,canonical.data());
  if(stats.errstatus)throw runtime_error("nauty canonicalization failed");
  for(int i=0;i<N;++i)inverse[lab[i]]=i;
  string key;key.push_back(char(T));key.push_back(char(k.edges));
  for(int p=0;p<T;++p){
    int original=lab[p];if(original>=T)throw runtime_error("nauty color partition changed");
    vector<Mask> singles;Mask both=0;
    for(auto ch:k.choices[original]){
      if(!ch.a)continue;Mask renamed=0;
      for(int e=0;e<k.edges;++e)if(ch.killed&(Mask(1)<<e)){
        int ce=inverse[edge_base+e]-edge_base;
        if(ce<0||ce>=k.edges)throw runtime_error("nauty edge color changed");
        renamed|=Mask(1)<<ce;
      }
      if(ch.a==1)singles.push_back(renamed);else both=renamed;
    }
    sort(singles.begin(),singles.end());key.push_back(char(singles.size()));
    key.append(reinterpret_cast<const char*>(&both),sizeof(Mask));
    for(auto mask:singles)key.append(reinterpret_cast<const char*>(&mask),sizeof(Mask));
  }
  return key;
}
