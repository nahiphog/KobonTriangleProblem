"""Build the integrated exhaustive core/relaxation program reproducibly."""
from pathlib import Path
p=Path(__file__).parent
source=(p/'multiple_core_enum.cpp').read_text()
start=source.index('void emit(){');end=source.index('void search(',start)
source=source[:start]+'''#include "core_kernel.hpp"
int shard=0,shards=1;uint64_t prefix_index=0;double max_seconds=0;
void emit(){
  ++found;if(connected_only&&!connected_core()){++disconnected_cores;return;}
  auto kernel=make_kernel();int margin=kernel_minimum(kernel);++kernel_hist[margin];
  if(margin<kernel_min){
    kernel_min=margin;out<<"{\\"margin\\":"<<margin<<",\\"word\\":[";
    for(size_t i=0;i<word.size();++i){if(i)out<<",";out<<"["<<word[i].g<<","<<word[i].m<<"]";}
    out<<"]}\\n";out.flush();
    cerr<<"new minimum="<<margin<<" cores="<<found<<"\\n";
  }
}
'''+source[end:]
source=source.replace('++nodes;','''++nodes;
  if(max_seconds && (nodes&65535)==0 && chrono::duration<double>(chrono::steady_clock::now()-started).count()>=max_seconds){stopped=true;return;}
  if(word.size()==6 && (prefix_index++%shards)!=(uint64_t)shard)return;''')
source=source.replace('out.open(argv[2]);','''if(argc>5)shard=atoi(argv[5]);if(argc>6)shards=atoi(argv[6]);if(argc>7)max_seconds=atof(argv[7]);
  if(argc>8)connected_only=atoi(argv[8])!=0;
  if(shards<1||shard<0||shard>=shards)return 1;
  out.open(argv[2]);''')
source=source.replace('<<",\\"seconds\\":"<<seconds<<"}\\n";', '''<<",\\"seconds\\":"<<seconds<<",\\"triple_points\\":"<<target
      <<",\\"shard\\":"<<shard<<",\\"shards\\":"<<shards<<",\\"minimum\\":"<<kernel_min
      <<",\\"cache_hits\\":"<<kernel_hits<<",\\"cache_misses\\":"<<kernel_misses
      <<",\\"connected_only\\":"<<(connected_only?"true":"false")<<",\\"disconnected_cores\\":"<<disconnected_cores<<",\\"histogram\\":{";
  bool first=true;for(auto [margin,count]:kernel_hist){if(!first)cout<<",";first=false;cout<<"\\""<<margin<<"\\":"<<count;}cout<<"}}\\n";''')
(p/'core_kernel_enum.cpp').write_text(source)
(p/'core_kernel_standalone.cpp').write_text(source.replace('#include "core_kernel.hpp"',(p/'core_kernel.hpp').read_text()))
