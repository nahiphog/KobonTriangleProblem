// Exact exhaustive open-cell pencil sweep around a fixed 72-triangle seed.
// Only one line changes; all original multiple points are preserved.
#include <algorithm>
#include <array>
#include <climits>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using namespace std;using I=__int128_t;using L=array<long long,3>;
struct Rat{long long p,q;bool operator<(const Rat&o)const{return I(p)*o.q<I(o.p)*q;}bool operator==(const Rat&o)const{return p==o.p&&q==o.q;}};
long long narrow(I x){if(x<LLONG_MIN||x>LLONG_MAX)throw runtime_error("coefficient overflow");return (long long)x;}
I det(const L&a,const L&b,const L&c){return I(a[0])*(I(b[1])*c[2]-I(b[2])*c[1])-I(a[1])*(I(b[0])*c[2]-I(b[2])*c[0])+I(a[2])*(I(b[0])*c[1]-I(b[1])*c[0]);}
I delta(const L&a,const L&b){return I(a[0])*b[1]-I(a[1])*b[0];}
int sign(I x){return (x>0)-(x<0);}
Rat rational(I p,I q){if(!q)throw runtime_error("zero denominator");if(q<0){p=-p;q=-q;}long long a=narrow(p),b=narrow(q),g=gcd(a,b);return {a/g,b/g};}
L normalize(L l){long long g=gcd(gcd(l[0],l[1]),l[2]);for(auto&x:l)x/=g;for(auto x:l)if(x){if(x<0)for(auto&y:l)y=-y;break;}return l;}
int triangles(const vector<L>&lines){
 int d[16][16],s[16][16][16]={0};int n=lines.size();
 for(int i=0;i<n;++i)for(int j=0;j<n;++j)d[i][j]=sign(delta(lines[i],lines[j]));
 for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)for(int k=j+1;k<n;++k){int v=sign(det(lines[i],lines[j],lines[k]));
  s[i][j][k]=s[j][k][i]=s[k][i][j]=v;s[j][i][k]=s[i][k][j]=s[k][j][i]=-v;
 }
 int result=0;
 for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)for(int k=j+1;k<n;++k){
  if(!s[i][j][k]||!d[i][j]||!d[i][k]||!d[j][k])continue;bool face=true;
  for(int l=0;l<n&&face;++l){if(l==i||l==j||l==k)continue;
   int a=s[i][j][l]*d[i][j],b=s[i][k][l]*d[i][k],c=s[j][k][l]*d[j][k];
   if(min({a,b,c})<0&&max({a,b,c})>0)face=false;
  }
  result+=face;
 }
 return result;
}
int main(int argc,char**argv){
 if(argc!=3)return 1;ifstream input(argv[1]);ofstream output(argv[2]);vector<L>seed(16);
 long long maxseed=0;for(auto&l:seed)for(auto&x:l){input>>x;maxseed=max(maxseed,abs(x));}
 if(!input||maxseed>1000000)throw runtime_error("input bound: fixed coefficients <= 1e6");
 // Every determinant has at most one changed line, with int64 coefficients.
 // 6 * 2^63 * (1e6)^2 < 2^127, so all determinant operations fit signed 128.
 set<int>dirty;vector<array<int,3>>existing;
 for(int i=0;i<16;++i)for(int j=i+1;j<16;++j)for(int k=j+1;k<16;++k)if(!det(seed[i],seed[j],seed[k])){existing.push_back({i,j,k});dirty.insert(i);dirty.insert(j);dirty.insert(k);}
 if(existing.size()!=2||triangles(seed)!=72)throw runtime_error("unexpected seed");
 long long cells=0,pencils=0;int best=0;map<int,long long>hist;
 for(int removed=0;removed<16;++removed){if(dirty.count(removed))continue;vector<L>base;vector<int>labels;
  for(int i=0;i<16;++i)if(i!=removed){base.push_back(seed[i]);labels.push_back(i);}
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j){
   if(!dirty.count(labels[i])&&!dirty.count(labels[j]))continue;
   bool simple=true;for(int k=0;k<15;++k)if(k!=i&&k!=j&&!det(base[i],base[j],base[k]))simple=false;
   if(!simple)continue;++pencils;const L&A=base[i],&B=base[j];vector<Rat>roots;
   for(int u=0;u<15;++u)for(int v=u+1;v<15;++v){I a=det(A,base[u],base[v]),b=det(B,base[u],base[v]);if(b)roots.push_back(rational(-a,b));}
   for(int u=0;u<15;++u){I a=delta(A,base[u]),b=delta(B,base[u]);if(b)roots.push_back(rational(-a,b));}
   sort(roots.begin(),roots.end());roots.erase(unique(roots.begin(),roots.end()),roots.end());if(roots.empty())throw runtime_error("no pencil events");
   for(int cell=0;cell<=(int)roots.size();++cell){Rat parameter;
    if(cell==0)parameter={roots.front().p/roots.front().q-2,1};
    else if(cell==(int)roots.size())parameter={roots.back().p/roots.back().q+2,1};
    else parameter={narrow(I(roots[cell-1].p)+roots[cell].p),narrow(I(roots[cell-1].q)+roots[cell].q)};
    L line;for(int k=0;k<3;++k)line[k]=narrow(I(parameter.q)*A[k]+I(parameter.p)*B[k]);line=normalize(line);
    vector<L>candidate=seed;candidate[removed]=line;int T=triangles(candidate);++cells;++hist[T];
    if(T>best||T>=72){best=max(best,T);output<<"{\"T\":"<<T<<",\"removed\":"<<removed<<",\"through\":["<<labels[i]<<','<<labels[j]<<"],\"line\":["<<line[0]<<','<<line[1]<<','<<line[2]<<"]}\n";output.flush();}
   }
  }
 }
 cout<<"{\"complete\":true,\"pencils\":"<<pencils<<",\"cells\":"<<cells<<",\"maximum_triangles\":"<<best<<",\"histogram\":{";
 bool first=true;for(auto [T,count]:hist){if(!first)cout<<',';first=false;cout<<'"'<<T<<"\":"<<count;}cout<<"}}\n";
}
