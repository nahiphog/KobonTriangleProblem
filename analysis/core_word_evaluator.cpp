// Exact relaxation of supplied wiring words; no claim of exhaustive coverage.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
struct Event{int g,m;array<int,3> lines;};
int n,target;vector<Event> word;
#include "core_kernel.hpp"
int main(int argc,char**argv){
  if(argc<4)return 1;n=atoi(argv[1]);target=atoi(argv[2]);
  if(n<3||n>10||target<1||target>16)return 1;
  ifstream in(argv[3]);string line;uint64_t checked=0;
  while(getline(in,line)){
    vector<int> values;for(const char*p=line.c_str();*p;){if(*p>='0'&&*p<='9'){char*end;values.push_back(strtol(p,&end,10));p=end;}else ++p;}
    if(values.size()%2)throw runtime_error("bad word");
    vector<int> perm(n);for(int i=0;i<n;++i)perm[i]=i;word.clear();
    for(size_t i=0;i<values.size();i+=2){int g=values[i],m=values[i+1];
      if(m<2||m>3||g<0||g+m>n)throw runtime_error("bad move");
      Event e{g,m,{0,0,0}};for(int j=0;j<m;++j){e.lines[j]=perm[g+j];if(j&&perm[g+j-1]>=perm[g+j])throw runtime_error("crossed pair twice");}
      word.push_back(e);reverse(perm.begin()+g,perm.begin()+g+m);
    }
    for(int i=0;i<n;++i)if(perm[i]!=n-1-i)throw runtime_error("incomplete word");
    auto k=make_kernel();int margin=kernel_minimum(k);++checked;++kernel_hist[margin];
    if(margin<kernel_min){kernel_min=margin;cout<<"{\"margin\":"<<margin<<",\"word\":"<<line<<"}\n";cout.flush();}
  }
  cerr<<"{\"checked\":"<<checked<<",\"minimum\":"<<kernel_min<<",\"cache_hits\":"<<kernel_hits<<",\"cache_misses\":"<<kernel_misses<<",\"histogram\":{";
  bool first=true;for(auto [margin,count]:kernel_hist){if(!first)cerr<<",";first=false;cerr<<"\""<<margin<<"\":"<<count;}cerr<<"}}\n";
}
