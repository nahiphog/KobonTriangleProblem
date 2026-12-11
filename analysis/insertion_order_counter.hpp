// Independent exact triangle count by consecutive intersection orders.
// The primary search uses line-side signs. This counter shares no face tests.
struct OrderCounter {
 vector<V> base,points;
 map<string,int> ids;
 array<array<int,16>,16> pair{};
 vector<vector<int>> along;
 OrderCounter(const vector<V>&input):base(input),along(15){
  for(int i=0;i<15;++i)for(int j=i+1;j<15;++j){V p=cross(base[i],base[j]);if(p[2]==0)throw runtime_error("parallel base in order counter");
   auto [it,fresh]=ids.emplace(key(p),points.size());if(fresh)points.push_back(p);pair[i][j]=pair[j][i]=it->second;
  }
  for(int i=0;i<15;++i){set<int> unique;for(int j=0;j<15;++j)if(i!=j)unique.insert(pair[i][j]);along[i].assign(unique.begin(),unique.end());int axis=base[i][1]!=0?0:1;
   sort(along[i].begin(),along[i].end(),[&](int a,int b){return points[a][axis]*points[b][2]<points[b][axis]*points[a][2];});
  }
 }
 int count(const V&line){
  vector<V> all=points;map<string,int> extra;auto pairs=pair;int rank[16][128];for(auto&row:rank)fill(begin(row),end(row),-1);
  vector<int> moving;
  for(int i=0;i<15;++i){V p=cross(base[i],line);if(p[2]==0)throw runtime_error("parallel insertion");string k=key(p);int id;
   auto old=ids.find(k);if(old!=ids.end())id=old->second;else{auto [it,fresh]=extra.emplace(k,all.size());if(fresh)all.push_back(p);id=it->second;}
   pairs[i][15]=pairs[15][i]=id;moving.push_back(id);
   vector<int> ordered=along[i];if(find(ordered.begin(),ordered.end(),id)==ordered.end()){
    int axis=base[i][1]!=0?0:1;auto position=lower_bound(ordered.begin(),ordered.end(),id,[&](int a,int b){return all[a][axis]*all[b][2]<all[b][axis]*all[a][2];});ordered.insert(position,id);
   }
   for(int j=0;j<(int)ordered.size();++j)rank[i][ordered[j]]=j;
  }
  sort(moving.begin(),moving.end());moving.erase(unique(moving.begin(),moving.end()),moving.end());int axis=line[1]!=0?0:1;
  sort(moving.begin(),moving.end(),[&](int a,int b){return all[a][axis]*all[b][2]<all[b][axis]*all[a][2];});
  for(int j=0;j<(int)moving.size();++j)rank[15][moving[j]]=j;
  int T=0;for(int i=0;i<16;++i)for(int j=i+1;j<16;++j)for(int k=j+1;k<16;++k){int a=pairs[i][j],b=pairs[i][k],c=pairs[j][k];if(a==b||a==c||b==c)continue;
   if(abs(rank[i][a]-rank[i][b])==1&&abs(rank[j][a]-rank[j][c])==1&&abs(rank[k][b]-rank[k][c])==1)++T;
  }
  return T;
 }
};
