// Exact projective-face objective for one-line replacement searches.
// Positive/negative masks test all four projective triangles on three lines.
struct ProjectiveInsertionCounter {
 vector<V>base,points;int pair[15][15],d[15][15];
 vector<unsigned>positive,negative;
 struct F {array<int,3>p;int b,c;};vector<F>faces;
 ProjectiveInsertionCounter(const vector<V>&b):base(b){
  map<string,int>ids;
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j){V p=cross(base[i],base[j]);auto[it,fresh]=ids.emplace(key(p),points.size());if(fresh)points.push_back(p);pair[i][j]=pair[j][i]=it->second;
   d[i][j]=sign(base[i][0]*base[j][1]-base[i][1]*base[j][0]);d[j][i]=-d[i][j];}
  for(auto p:points){unsigned yes=0,no=0;for(int k=0;k<15;++k){int s=sign(dot(base[k],p));if(s>0)yes|=1u<<k;else if(s<0)no|=1u<<k;}positive.push_back(yes);negative.push_back(no);}
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j)for(int k=j+1;k<15;++k){int a=pair[i][j],b=pair[i][k],c=pair[j][k];if(a==b||a==c||b==c)continue;unsigned mask=32767u^((1u<<i)|(1u<<j)|(1u<<k));
   for(int sb:{-1,1})for(int sc:{-1,1})if(compatible(positive[a],negative[a],sb>0?positive[b]:negative[b],sb>0?negative[b]:positive[b],sc>0?positive[c]:negative[c],sc>0?negative[c]:positive[c],mask))faces.push_back({{a,b,c},sb,sc});
  }
 }
 static bool compatible(unsigned ap,unsigned an,unsigned bp,unsigned bn,unsigned cp,unsigned cn,unsigned mask){return !((ap&bn|an&bp|ap&cn|an&cp|bp&cn|bn&cp)&mask);}
 int count(const V&line){
  vector<int>side;for(auto p:points)side.push_back(sign(dot(line,p)));
  unsigned np[15]={0},nn[15]={0};
  for(int i=0;i<15;++i){int nd=sign(line[0]*base[i][1]-line[1]*base[i][0]);if(!nd)throw runtime_error("parallel projective representative");
   for(int k=0;k<15;++k)if(k!=i){int s=side[pair[i][k]]*d[i][k]*nd;if(s>0)np[i]|=1u<<k;else if(s<0)nn[i]|=1u<<k;}
  }
  int total=0;for(auto f:faces){int a=side[f.p[0]],b=f.b*side[f.p[1]],c=f.c*side[f.p[2]];total+=!(min({a,b,c})<0&&max({a,b,c})>0);}
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j){int a=pair[i][j];if(!side[a])continue;unsigned mask=32767u^((1u<<i)|(1u<<j));
   for(int sb:{-1,1})for(int sc:{-1,1})total+=compatible(positive[a],negative[a],sb>0?np[i]:nn[i],sb>0?nn[i]:np[i],sc>0?np[j]:nn[j],sc>0?nn[j]:np[j],mask);
  }
  return total;
 }
};
