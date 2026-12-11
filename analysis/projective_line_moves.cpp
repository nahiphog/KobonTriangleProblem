// Exhaust replacements of a line incident with multiple points, retaining
// exactly three connected triple points. Generic clean-line moves are separate.
#define main dual_cells_unused_main
#include "projective_dual_cells.cpp"
#undef main
int main(int argc,char**argv){
 if(argc!=3)return 1;ifstream input(argv[1]);ofstream output(argv[2]);vector<V>seed(16);
 for(auto&l:seed)for(auto&x:l)input>>x;if(!input)throw runtime_error("bad seed");
 vector<array<int,3>>original;
 for(int i=0;i<16;++i)for(int j=i+1;j<16;++j)for(int k=j+1;k<16;++k)if(dot(seed[k],cross(seed[i],seed[j]))==0)original.push_back({i,j,k});
 if(original.size()!=3)throw runtime_error("expected three triples");
 long long checked=0,pencils=0;int best=0;bool found=false;map<int,long long>hist;map<string,int>bestType;
 for(int removed=0;removed<16&&!found;++removed){int required=0;for(auto tri:original)required+=find(tri.begin(),tri.end(),removed)!=tri.end();if(!required)continue;
  vector<V>base;for(int i=0;i<16;++i)if(i!=removed)base.push_back(seed[i]);vector<V>points;vector<unsigned>incidence;map<string,int>ids;
  ProjectiveInsertionCounter projective(base);
  #ifdef SECOND_COUNTER
  OrderCounter counter(base);
  #endif
  int pair[15][15],d[15][15],s[15][15][15]={0};
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j){V p=cross(base[i],base[j]);if(p[2]==0)throw runtime_error("parallel base");
   auto [it,fresh]=ids.emplace(key(p),points.size());if(fresh){points.push_back(p);incidence.push_back(0);}int id=it->second;incidence[id]|=(1u<<i)|(1u<<j);pair[i][j]=pair[j][i]=id;
   d[i][j]=sign(base[i][0]*base[j][1]-base[i][1]*base[j][0]);d[j][i]=-d[i][j];
  }
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j)for(int k=j+1;k<15;++k){int v=sign(dot(base[k],points[pair[i][j]]))*d[i][j];
   s[i][j][k]=s[j][k][i]=s[k][i][j]=v;s[j][i][k]=s[i][k][j]=s[k][j][i]=-v;
  }
  vector<array<int,3>>basefaces;vector<unsigned>oldtriples;
  for(unsigned inc:incidence)if(__builtin_popcount(inc)==3)oldtriples.push_back(inc);
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j)for(int k=j+1;k<15;++k){if(!s[i][j][k])continue;bool face=true;
   for(int l=0;l<15&&face;++l){if(l==i||l==j||l==k)continue;int a=s[i][j][l]*d[i][j],b=s[i][k][l]*d[i][k],c=s[j][k][l]*d[j][k];if(min({a,b,c})<0&&max({a,b,c})>0)face=false;}
   if(face)basefaces.push_back({pair[i][j],pair[i][k],pair[j][k]});
  }
  auto connected=[](const vector<unsigned>&triples){unsigned seen=triples[0];for(int pass=0;pass<3;++pass)for(unsigned m:triples)if(m&seen)seen|=m;unsigned all=0;for(unsigned m:triples)all|=m;return seen==all;};
  auto evaluate=[&](V line){
   int nd[15];for(int i=0;i<15;++i){nd[i]=sign(line[0]*base[i][1]-line[1]*base[i][0]);if(!nd[i])return;}
   vector<int>side;vector<unsigned>triples=oldtriples;
   for(int p=0;p<(int)points.size();++p){int v=sign(dot(line,points[p]));side.push_back(v);if(!v){if(__builtin_popcount(incidence[p])!=2)return;triples.push_back(incidence[p]|(1u<<15));}}
   if(triples.size()!=3||!connected(triples))return;
   int T=0;for(auto f:basefaces)if(!(min({side[f[0]],side[f[1]],side[f[2]]})<0&&max({side[f[0]],side[f[1]],side[f[2]]})>0))++T;
   for(int i=0;i<15;++i)for(int j=i+1;j<15;++j){if(!side[pair[i][j]])continue;bool face=true;
    for(int k=0;k<15&&face;++k){if(k==i||k==j)continue;int a=s[i][j][k]*d[i][j],b=side[pair[i][k]]*d[i][k]*nd[i],c=side[pair[j][k]]*d[j][k]*nd[j];if(min({a,b,c})<0&&max({a,b,c})>0)face=false;}
    T+=face;
   }
   #ifdef SECOND_COUNTER
   if(counter.count(line)!=T)throw runtime_error("independent order count mismatch");
   #endif
   unsigned common=triples[0]&triples[1]&triples[2];int links=0;for(int i=0;i<3;++i)for(int j=i+1;j<3;++j)links+=bool(triples[i]&triples[j]);
   string type=common?"collinear":links==3?"triangle":"path";
   T=projective.count(line);
   ++checked;++hist[T];if(T>best||T>=74||T>bestType[type]){best=max(best,T);bestType[type]=max(bestType[type],T);line=norm(line);output<<"{\"F\":"<<T<<",\"type\":\""<<type<<"\",\"removed\":"<<removed<<",\"line\":["<<line[0]<<','<<line[1]<<','<<line[2]<<"]}\n";output.flush();}if(T>=100000)found=true;
  };
  if(required==1){
   for(int p=0;p<(int)points.size()&&!found;++p){if(__builtin_popcount(incidence[p])!=2)continue;auto test=oldtriples;test.push_back(incidence[p]|(1u<<15));if(!connected(test))continue;++pencils;
    vector<int>labels;for(int i=0;i<15;++i)if(incidence[p]&(1u<<i))labels.push_back(i);V A=base[labels[0]],B=base[labels[1]];vector<Rat>roots;
    auto addroot=[&](Z a,Z b){if(b==0)return;if(b<0){a=-a;b=-b;}Z g=gcdz(a,b);roots.push_back({-a/g,b/g});};
    for(auto q:points)addroot(dot(A,q),dot(B,q));
    for(auto l:base)addroot(A[0]*l[1]-A[1]*l[0],B[0]*l[1]-B[1]*l[0]);
    sort(roots.begin(),roots.end());roots.erase(unique(roots.begin(),roots.end()),roots.end());
    for(int gap=0;gap<=(int)roots.size()&&!found;++gap){Rat r;
     if(gap==0)r={roots.front().p/roots.front().q-2,1};else if(gap==(int)roots.size())r={roots.back().p/roots.back().q+2,1};else r={roots[gap-1].p+roots[gap].p,roots[gap-1].q+roots[gap].q};
     V line;for(int k=0;k<3;++k)line[k]=r.q*A[k]+r.p*B[k];evaluate(line);
    }
   }
  }else{
   set<string>seen;for(int p=0;p<(int)points.size()&&!found;++p)if(__builtin_popcount(incidence[p])==2)
    for(int q=p+1;q<(int)points.size()&&!found;++q)if(__builtin_popcount(incidence[q])==2){V line=cross(points[p],points[q]);if(seen.insert(key(line)).second)evaluate(line);}
  }
  cerr<<"{\"removed\":"<<removed<<",\"required_new_triples\":"<<required<<",\"checked\":"<<checked<<",\"maximum\":"<<best<<"}\n";
 }
 cout<<"{\"complete\":"<<(found?"false":"true")<<",\"found_target\":"<<(found?"true":"false")<<",\"pencils\":"<<pencils<<",\"checked\":"<<checked<<",\"maximum_projective_faces\":"<<best<<",\"histogram\":{";
 bool first=true;for(auto [T,count]:hist){if(!first)cout<<',';first=false;cout<<'"'<<T<<"\":"<<count;}cout<<"},\"best_by_type\":{";first=true;for(auto [type,T]:bestType){if(!first)cout<<',';first=false;cout<<'"'<<type<<"\":"<<T;}cout<<"}}\n";
}
