// Exhaust all lines through two vertices of a fixed simple fifteen-line base.
#define main dual_cells_unused_main
#include "one_line_dual_cells.cpp"
#undef main
int main(int argc,char**argv){
 if(argc!=3)return 1;ifstream input(argv[1]);ofstream output(argv[2]);vector<V>base(15);
 for(auto&l:base)for(auto&x:l)input>>x;if(!input)throw runtime_error("bad base");
 vector<V>points;int pair[15][15],d[15][15],s[15][15][15]={0};
 for(int i=0;i<15;++i)for(int j=i+1;j<15;++j){V p=cross(base[i],base[j]);if(p[2]==0)throw runtime_error("parallel base");
  pair[i][j]=pair[j][i]=points.size();points.push_back(p);d[i][j]=sign(base[i][0]*base[j][1]-base[i][1]*base[j][0]);d[j][i]=-d[i][j];
 }
 for(int i=0;i<15;++i)for(int j=i+1;j<15;++j)for(int k=j+1;k<15;++k){int v=sign(dot(base[k],points[pair[i][j]]))*d[i][j];if(!v)throw runtime_error("base is not simple");
  s[i][j][k]=s[j][k][i]=s[k][i][j]=v;s[j][i][k]=s[i][k][j]=s[k][j][i]=-v;
 }
 vector<array<int,3>>basefaces;
 for(int i=0;i<15;++i)for(int j=i+1;j<15;++j)for(int k=j+1;k<15;++k){bool face=true;
  for(int l=0;l<15&&face;++l){if(l==i||l==j||l==k)continue;int a=s[i][j][l]*d[i][j],b=s[i][k][l]*d[i][k],c=s[j][k][l]*d[j][k];if(min({a,b,c})<0&&max({a,b,c})>0)face=false;}
  if(face)basefaces.push_back({pair[i][j],pair[i][k],pair[j][k]});
 }
 set<string>seen;map<int,int>best;map<std::pair<int,int>,long long>hist;long long checked=0;
 for(int u=0;u<(int)points.size();++u)for(int v=u+1;v<(int)points.size();++v){
  V line=cross(points[u],points[v]);if(!seen.insert(key(line)).second)continue;int nd[15];bool parallel=false;
  for(int i=0;i<15;++i){nd[i]=sign(line[0]*base[i][1]-line[1]*base[i][0]);if(!nd[i])parallel=true;}if(parallel)continue;
  vector<int>side;int triples=0;for(auto p:points){int q=sign(dot(line,p));side.push_back(q);triples+=q==0;}
  int T=0;for(auto f:basefaces)if(!(min({side[f[0]],side[f[1]],side[f[2]]})<0&&max({side[f[0]],side[f[1]],side[f[2]]})>0))++T;
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j){if(!side[pair[i][j]])continue;bool face=true;
   for(int k=0;k<15&&face;++k){if(k==i||k==j)continue;int a=s[i][j][k]*d[i][j],b=side[pair[i][k]]*d[i][k]*nd[i],c=side[pair[j][k]]*d[j][k]*nd[j];if(min({a,b,c})<0&&max({a,b,c})>0)face=false;}
   T+=face;
  }
  ++checked;++hist[{triples,T}];if(!best.count(triples)||T>best[triples]||T>=71){best[triples]=max(best[triples],T);output<<"{\"T\":"<<T<<",\"triples\":"<<triples<<",\"line\":["<<line[0]<<','<<line[1]<<','<<line[2]<<"]}\n";}
 }
 cout<<"{\"complete\":true,\"checked\":"<<checked<<",\"base_triangles\":"<<basefaces.size()<<",\"best_by_triple_count\":{";
 bool first=true;for(auto [t,T]:best){if(!first)cout<<',';first=false;cout<<'"'<<t<<"\":"<<T;}cout<<"},\"histogram\":[";first=true;
 for(auto [key,count]:hist){if(!first)cout<<',';first=false;cout<<"["<<key.first<<','<<key.second<<','<<count<<']';}cout<<"]}\n";
}
