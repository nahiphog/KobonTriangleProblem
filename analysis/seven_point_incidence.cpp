// Enumerate abstract linear incidence systems: seven triple points, ten lines.
// Pairwise intersections unique. This is a necessary combinatorial superset.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
#include <nauty/nauty.h>
using std::vector;using std::array;using std::string;using std::map;
using std::ofstream;using std::cout;using std::runtime_error;
using std::sort;using std::greater;
int N=7,C=10,target=11;
vector<int> lines,highs,pairs;
array<int,7> degrees{};
std::set<string> partial,finished;
map<vector<int>,long long> profiles;
long long raw=0,highstates=0;
ofstream out;
int size(int mask){return __builtin_popcount((unsigned)mask);}
string canonical(const vector<int>& groups){
 int n=N+groups.size(),m=SETWORDSNEEDED(n);
 vector<graph> g(n*m),cg(n*m);vector<int> lab(n),ptn(n,1),orbits(n);
 EMPTYGRAPH(g.data(),m,n);
 for(int i=0;i<n;++i)lab[i]=i;
 ptn[N-1]=0;ptn[n-1]=0;
 for(int j=0;j<(int)groups.size();++j)for(int i=0;i<N;++i)
  if(groups[j]&(1<<i))ADDONEEDGE(g.data(),i,N+j,m);
 DEFAULTOPTIONS_GRAPH(opts);opts.getcanon=TRUE;opts.defaultptn=FALSE;statsblk stats;
 densenauty(g.data(),lab.data(),ptn.data(),orbits.data(),&opts,&stats,m,n,cg.data());
 if(stats.errstatus)throw runtime_error("nauty failed");
 string key;key.push_back(char(n));
 for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)key.push_back(ISELEMENT(GRAPHROW(cg.data(),i,m),j)?'1':'0');
 return key;
}
bool compatible(int g){
 for(int h:lines)if(size(g&h)>1)return false;
 for(int i=0;i<N;++i)if((g&(1<<i))&&degrees[i]>=3)return false;
 return true;
}
void change(int g,int delta){for(int i=0;i<N;++i)if(g&(1<<i))degrees[i]+=delta;}
void accept(){
 int seen=1;
 for(int pass=0;pass<N;++pass)for(int g:lines)if(g&seen)seen|=g;
 if(seen!=(1<<N)-1)return;
 ++raw;string key=canonical(lines);if(!finished.insert(key).second)return;
 vector<int> profile;int private_count=0;
 for(int g:lines)profile.push_back(size(g));
 for(int d:degrees)private_count+=3-d;
 for(int i=0;i<private_count;++i)profile.push_back(1);
 sort(profile.begin(),profile.end(),greater<int>());
 if(profile.size()!=10)throw runtime_error("wrong line count");
 profiles[profile]++;
 out<<"{\"groups\":[";bool first=true;
 for(int g:lines){if(!first)out<<",";first=false;out<<"[";bool f=true;for(int i=0;i<N;++i)if(g&(1<<i)){if(!f)out<<",";f=false;out<<i;}out<<"]";}
 for(int i=0;i<N;++i)for(int j=degrees[i];j<3;++j){if(!first)out<<",";first=false;out<<"["<<i<<"]";}
 out<<"]}\n";
}
void pairsearch(int start,int left){
 if(!left){accept();return;}
 if((int)pairs.size()-start<left)return;
 int capacity=0;for(int d:degrees)capacity+=3-d;
 if(capacity<2*left)return;
 for(int j=start;j<(int)pairs.size();++j){int g=pairs[j];if(!compatible(g))continue;
  lines.push_back(g);change(g,1);pairsearch(j+1,left-1);change(g,-1);lines.pop_back();
 }
}
void highsearch(int cost){
 // Explore every extension, rather than a label-dependent increasing order.
 // Canonical partial-state deduplication is consequently safe.
 string key=canonical(lines);if(!partial.insert(key).second)return;
 ++highstates;
 if(!lines.empty()&&cost<=target)pairsearch(0,target-cost);
 for(int g:highs){int next=cost+size(g)-1;if(next>target||!compatible(g))continue;
  lines.push_back(g);change(g,1);highsearch(next);change(g,-1);lines.pop_back();
 }
}
int main(int argc,char**argv){
 if(argc!=2)return 1;out.open(argv[1]);
 for(int g=1;g<(1<<N);++g){if(size(g)==2)pairs.push_back(g);else if(size(g)>=3)highs.push_back(g);}
 highsearch(0);
 cout<<"{\"complete\":true,\"high_states\":"<<highstates<<",\"labeled_pair_completions\":"<<raw<<",\"isomorphism_types\":"<<finished.size()<<",\"profiles\":[";
 bool first=true;for(auto [p,count]:profiles){if(!first)cout<<",";first=false;cout<<"{\"line_sizes\":[";for(int j=0;j<(int)p.size();++j){if(j)cout<<",";cout<<p[j];}cout<<"],\"count\":"<<count<<"}";}
 cout<<"]}\n";
}
