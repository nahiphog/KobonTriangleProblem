// Exact representatives of all generic one-line insertion cells.
// Dual constraints include finite vertices AND parallelism points at infinity.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
#include <boost/multiprecision/cpp_int.hpp>
using namespace std;using Z=boost::multiprecision::cpp_int;using V=array<Z,3>;
Z absolute(Z x){return x<0?-x:x;}
Z gcdz(Z a,Z b){a=absolute(a);b=absolute(b);while(b!=0){Z r=a%b;a=b;b=r;}return a;}
V norm(V v){Z g=gcdz(gcdz(v[0],v[1]),v[2]);if(g==0)throw runtime_error("zero projective vector");for(auto&x:v)x/=g;
 Z first=v[2]!=0?v[2]:v[0]!=0?v[0]:v[1];if(first<0)for(auto&x:v)x=-x;return v;}
V cross(const V&a,const V&b){return norm({a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]});}
Z dot(const V&a,const V&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
int sign(const Z&x){return x>0?1:x<0?-1:0;}
string key(const V&v){return v[0].str()+","+v[1].str()+","+v[2].str();}
struct Rat{Z p,q;bool operator<(const Rat&o)const{return p*o.q<o.p*q;}bool operator==(const Rat&o)const{return p*o.q==o.p*q;}};
#ifdef SECOND_COUNTER
#include "insertion_order_counter.hpp"
#endif
#include "projective_insertion_counter.hpp"
int main(int argc,char**argv){
 if(argc!=3)return 1;ifstream input(argv[1]);ofstream output(argv[2]);vector<V>seed(16);
 for(auto&l:seed)for(auto&x:l)input>>x;if(!input)throw runtime_error("bad seed");
 set<int>dirty;int triples=0;
 for(int i=0;i<16;++i)for(int j=i+1;j<16;++j)for(int k=j+1;k<16;++k)if(dot(seed[k],cross(seed[i],seed[j]))==0){++triples;dirty.insert(i);dirty.insert(j);dirty.insert(k);}
 if(triples!=3)throw runtime_error("expected three triple points");
 long long cells=0,vertices=0;int best=0;map<int,long long>hist;bool found=false;
 for(int removed=0;removed<16&&!found;++removed){if(dirty.count(removed))continue;
  vector<V>base;for(int i=0;i<16;++i)if(i!=removed)base.push_back(seed[i]);
  ProjectiveInsertionCounter projective(base);
  #ifdef SECOND_COUNTER
  OrderCounter counter(base);
  #endif
  vector<V>points;map<string,int>ids;int pair[15][15],d[15][15],s[15][15][15]={0};
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j){V p=cross(base[i],base[j]);if(p[2]==0)throw runtime_error("parallel seed");
   auto [it,newp]=ids.emplace(key(p),points.size());if(newp)points.push_back(p);pair[i][j]=pair[j][i]=it->second;
   d[i][j]=sign(base[i][0]*base[j][1]-base[i][1]*base[j][0]);d[j][i]=-d[i][j];
  }
  int finite=points.size();for(auto l:base){V p=norm({-l[1],l[0],0});if(!ids.count(key(p))){ids[key(p)]=points.size();points.push_back(p);}}
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j)for(int k=j+1;k<15;++k){int v=sign(dot(base[k],points[pair[i][j]]))*d[i][j];
   s[i][j][k]=s[j][k][i]=s[k][i][j]=v;s[j][i][k]=s[i][k][j]=s[k][j][i]=-v;
  }
  vector<array<int,3>>basefaces;
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j)for(int k=j+1;k<15;++k){if(!s[i][j][k])continue;bool face=true;
   for(int l=0;l<15&&face;++l){if(l==i||l==j||l==k)continue;int a=s[i][j][l]*d[i][j],b=s[i][k][l]*d[i][k],c=s[j][k][l]*d[j][k];if(min({a,b,c})<0&&max({a,b,c})>0)face=false;}
   if(face)basefaces.push_back({pair[i][j],pair[i][k],pair[j][k]});
  }
  set<string>seen;
  for(int u=0;u<(int)points.size()&&!found;++u)for(int v=u+1;v<(int)points.size()&&!found;++v){
   V center=cross(points[u],points[v]);if(center[1]==0)continue;if(!seen.insert(key(center)).second)continue;++vertices;
   vector<Z>center_values;vector<Rat>roots;
   for(auto p:points){Z z=dot(center,p);center_values.push_back(z);if(z==0&&p[2]!=0)roots.push_back({-p[0],p[2]});}
   sort(roots.begin(),roots.end());roots.erase(unique(roots.begin(),roots.end()),roots.end());if(roots.empty())throw runtime_error("dual vertex without finite constraint");
   for(int gap=0;gap<=(int)roots.size()&&!found;++gap)for(int direction:{1,-1}){
    Rat r;if(gap==0)r={roots.front().p/roots.front().q-2,1};else if(gap==(int)roots.size())r={roots.back().p/roots.back().q+2,1};else r={roots[gap-1].p+roots[gap].p,roots[gap-1].q+roots[gap].q};
    V change={direction*r.q,0,direction*r.p};Z multiplier=1;
    for(int p=0;p<(int)points.size();++p)if(center_values[p]!=0){Z need=absolute(dot(change,points[p]))/absolute(center_values[p])+1;if(need>multiplier)multiplier=need;}
    V line;for(int k=0;k<3;++k)line[k]=multiplier*center[k]+change[k];line=norm(line);
    vector<int>side;for(auto p:points){int q=sign(dot(line,p));if(!q)throw runtime_error("non-generic sample");side.push_back(q);}
    int nd[15];for(int i=0;i<15;++i){nd[i]=sign(line[0]*base[i][1]-line[1]*base[i][0]);if(!nd[i])throw runtime_error("parallel sample");}
    int T=0;for(auto f:basefaces)if(!(min({side[f[0]],side[f[1]],side[f[2]]})<0&&max({side[f[0]],side[f[1]],side[f[2]]})>0))++T;
    for(int i=0;i<15;++i)for(int j=i+1;j<15;++j){bool face=true;
     for(int k=0;k<15&&face;++k){if(k==i||k==j)continue;
      int a=s[i][j][k]*d[i][j],b=side[pair[i][k]]*d[i][k]*nd[i],c=side[pair[j][k]]*d[j][k]*nd[j];
      if(min({a,b,c})<0&&max({a,b,c})>0)face=false;
     }
     T+=face;
    }
    #ifdef SECOND_COUNTER
    if(counter.count(line)!=T)throw runtime_error("independent order count mismatch");
    #endif
    int save_threshold=72;
    #ifdef PLATEAU
    save_threshold=71;
    #endif
    T=projective.count(line);save_threshold=74;
    ++cells;++hist[T];if(T>best||T>=save_threshold){best=max(best,T);output<<"{\"F\":"<<T<<",\"removed\":"<<removed<<",\"line\":["<<line[0]<<','<<line[1]<<','<<line[2]<<"]}\n";output.flush();}
    if(T>=100000){found=true;break;}
   }
  }
  cerr<<"{\"removed\":"<<removed<<",\"cells\":"<<cells<<",\"maximum\":"<<best<<"}\n";
 }
 cout<<"{\"complete\":"<<(found?"false":"true")<<",\"found_target\":"<<(found?"true":"false")<<",\"dual_vertices\":"<<vertices<<",\"cell_representatives\":"<<cells<<",\"maximum_projective_faces\":"<<best<<",\"histogram\":{";
 bool first=true;for(auto [T,count]:hist){if(!first)cout<<',';first=false;cout<<'"'<<T<<"\":"<<count;}cout<<"}}\n";
 return 0;
}
