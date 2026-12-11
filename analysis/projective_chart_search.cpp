// Enumerate affine-chart cells of a fixed real projective line arrangement.
// Every projective triangular face is counted by exact homogeneous side signs.
#define main insertion_unused_main
#include "one_line_dual_cells.cpp"
#undef main
struct Face {array<int,3> vertices,orientation,lines;};
int main(int argc,char**argv){
 if(argc!=3)return 1;ifstream input(argv[1]);ofstream output(argv[2]);vector<V>lines(16);
 for(auto&l:lines)for(auto&x:l)input>>x;if(!input)throw runtime_error("bad input");
 vector<V>points;map<string,int>ids;int pairs[16][16];
 for(int i=0;i<16;++i)for(int j=i+1;j<16;++j){V p=cross(lines[i],lines[j]);auto[it,fresh]=ids.emplace(key(p),points.size());if(fresh)points.push_back(p);pairs[i][j]=pairs[j][i]=it->second;}
 vector<vector<int>>sides(16,vector<int>(points.size()));
 for(int i=0;i<16;++i)for(int p=0;p<(int)points.size();++p)sides[i][p]=sign(dot(lines[i],points[p]));
 vector<Face>faces;
 for(int i=0;i<16;++i)for(int j=i+1;j<16;++j)for(int k=j+1;k<16;++k){
  int a=pairs[i][j],b=pairs[i][k],c=pairs[j][k];if(a==b||a==c||b==c)continue;
  for(int sb:{-1,1})for(int sc:{-1,1}){bool good=true;
   for(int l=0;l<16&&good;++l){if(l==i||l==j||l==k)continue;int x=sides[l][a],y=sb*sides[l][b],z=sc*sides[l][c];if(min({x,y,z})<0&&max({x,y,z})>0)good=false;}
   if(good)faces.push_back({{a,b,c},{1,sb,sc},{i,j,k}});
  }
 }
 auto count=[&](const V&infinity){vector<int>s;for(auto p:points)s.push_back(sign(dot(infinity,p)));int T=0;
  for(auto f:faces){int a=s[f.vertices[0]]*f.orientation[0],b=s[f.vertices[1]]*f.orientation[1],c=s[f.vertices[2]]*f.orientation[2];T+=(a!=0&&a==b&&a==c);}
  #ifdef CHART_AUDIT
  auto rawCross=[](const V&a,const V&b)->V{return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};};
  int pivot=0;while(infinity[pivot]==0)++pivot;V u={0,0,0},v={0,0,0};u[(pivot+1)%3]=1;v[(pivot+2)%3]=1;
  V c0=rawCross(v,infinity),c1=rawCross(infinity,u),c2=rawCross(u,v);vector<V>transformed;
  for(auto l:lines)transformed.push_back(norm({dot(l,c0),dot(l,c1),dot(l,c2)}));
  V last=transformed.back();transformed.pop_back();OrderCounter independent(transformed);
  if(independent.count(last)!=T)throw runtime_error("transformed chart order-count mismatch");
  #endif
  return T;};
 int initial=count({0,0,1}),best=initial;long long cells=0,vertices=0;map<int,long long>hist;set<string>seen;
 output<<"{\"T\":"<<initial<<",\"infinity\":[0,0,1]}\n";
 for(int u=0;u<(int)points.size();++u)for(int v=u+1;v<(int)points.size();++v){
  V center=cross(points[u],points[v]);if(center[1]==0)continue;if(!seen.insert(key(center)).second)continue;++vertices;
  vector<Z>values;vector<Rat>roots;
  for(auto p:points){Z z=dot(center,p);values.push_back(z);if(z==0&&p[2]!=0)roots.push_back({-p[0],p[2]});}
  sort(roots.begin(),roots.end());roots.erase(unique(roots.begin(),roots.end()),roots.end());if(roots.empty())throw runtime_error("missing finite constraint");
  for(int gap=0;gap<=(int)roots.size();++gap)for(int direction:{1,-1}){
   Rat r;if(gap==0)r={roots.front().p/roots.front().q-2,1};else if(gap==(int)roots.size())r={roots.back().p/roots.back().q+2,1};else r={roots[gap-1].p+roots[gap].p,roots[gap-1].q+roots[gap].q};
   V change={direction*r.q,0,direction*r.p};Z N=1;
   for(int p=0;p<(int)points.size();++p)if(values[p]!=0){Z need=absolute(dot(change,points[p]))/absolute(values[p])+1;if(need>N)N=need;}
   V infinity;for(int k=0;k<3;++k)infinity[k]=N*center[k]+change[k];infinity=norm(infinity);
   for(auto p:points)if(dot(infinity,p)==0)throw runtime_error("nongeneric infinity");
   int T=count(infinity);++hist[T];++cells;
   int threshold=100000;
   #ifdef PLATEAU
   threshold=71;
   #endif
   if(T>best||T>=threshold){best=max(best,T);output<<"{\"T\":"<<T<<",\"infinity\":["<<infinity[0]<<','<<infinity[1]<<','<<infinity[2]<<"]}\n";output.flush();}
  }
 }
 cout<<"{\"complete\":true,\"initial\":"<<initial<<",\"projective_triangles\":"<<faces.size()<<",\"maximum\":"<<best<<",\"dual_vertices\":"<<vertices<<",\"representatives\":"<<cells<<",\"histogram\":{";
 bool first=true;for(auto [T,c]:hist){if(!first)cout<<',';first=false;cout<<'"'<<T<<"\":"<<c;}cout<<"}}\n";
}
