// Exact clean-line relaxation using destroyed SHARED EDGES rather than faces.
// n, target, word, Event are supplied by the enumerator translation unit.
#include <unordered_map>
#include <map>
#include <stdexcept>
using Mask=uint64_t;
using Column=unsigned __int128;
struct Choice { Mask killed; int a,d; };
struct Kernel { int edges; vector<vector<Choice>> choices; string key; };
#ifdef KOBON_NAUTY
#include "core_nauty.hpp"
#endif
static unordered_map<string,int> kernel_cache;
#ifdef KOBON_NAUTY
static unordered_map<string,int> canonical_cache;
#endif
static map<int,uint64_t> kernel_hist;
static uint64_t kernel_hits=0,kernel_misses=0;
static int kernel_min=1000000;
static bool connected_only=false;
static uint64_t disconnected_cores=0;
static bool connected_core(){
  vector<unsigned> point_lines;
  for(auto e:word)if(e.m==3){unsigned mask=0;for(int j=0;j<3;++j)mask|=1u<<e.lines[j];point_lines.push_back(mask);}
  unsigned lines=point_lines[0],seen=1;
  for(int pass=0;pass<target;++pass)for(int p=0;p<target;++p)if(point_lines[p]&lines){lines|=point_lines[p];seen|=1u<<p;}
  return seen==((1u<<target)-1);
}
static Kernel make_kernel(){
  int pair[10][10],rank[10][64],sizes[10]={0},mi[64],point_count=0;
  for(auto& row:pair)fill(begin(row),end(row),-1);
  for(auto& row:rank)fill(begin(row),end(row),-1);fill(mi,mi+64,-1);
  for(int p=0;p<(int)word.size();++p){
    auto e=word[p];if(e.m==3)mi[p]=point_count++;
    for(int i=0;i<e.m;++i){int a=e.lines[i];rank[a][p]=sizes[a]++;
      for(int j=i+1;j<e.m;++j)pair[a][e.lines[j]]=pair[e.lines[j]][a]=p;
    }
  }
  if(point_count!=target)throw runtime_error("wrong triple count");
  Mask owner[10][10]={},sector[16][6]={};int faces=0;
  for(int a=0;a<n;++a)for(int b=a+1;b<n;++b)for(int c=b+1;c<n;++c){
    int p=pair[a][b],q=pair[a][c],r=pair[b][c];
    if(p==q||p==r||q==r)continue;
    if(abs(rank[a][p]-rank[a][q])!=1||abs(rank[b][p]-rank[b][r])!=1||abs(rank[c][q]-rank[c][r])!=1)continue;
    if(faces>=63)throw runtime_error("face mask overflow");Mask bit=Mask(1)<<faces++;
    owner[a][min(rank[a][p],rank[a][q])]|=bit;
    owner[b][min(rank[b][p],rank[b][r])]|=bit;
    owner[c][min(rank[c][q],rank[c][r])]|=bit;
    int vertices[3]={p,q,r},lines[3]={a,b,c};
    for(int v:vertices)if(mi[v]>=0){
      int rays[2],nr=0;
      for(int line:lines)if(rank[line][v]>=0){
        int other=-1;for(int u:vertices)if(u!=v&&rank[line][u]>=0)other=u;
        if(other<0)throw runtime_error("missing triangle endpoint");
        int pos=0;while(word[v].lines[pos]!=line)++pos;
        rays[nr++]=pos+(other>v?3:0);
      }
      if(nr!=2)throw runtime_error("bad corner");
      int i=min(rays[0],rays[1]),j=max(rays[0],rays[1]);
      if(j-i!=1&&j-i!=5)throw runtime_error("nonadjacent triangle sector");
      int s=j-i==1?i:5;if(sector[mi[v]][s])throw runtime_error("duplicate sector");
      sector[mi[v]][s]=bit;
    }
  }
  vector<Mask> shared;
  for(int i=0;i<n;++i)for(int j=0;j+1<sizes[i];++j){
    int uses=__builtin_popcountll(owner[i][j]);if(uses>2)throw runtime_error("edge has >2 faces");
    if(uses==2)shared.push_back(owner[i][j]);
  }
  int E=shared.size();if(E>55||target>16)throw runtime_error("kernel mask overflow");
  // Each column says which local single-leg choices destroy one shared edge.
  // Sorting columns canonically forgets the arbitrary edge numbering.
  vector<Column> columns(E,0);
  for(int p=0;p<target;++p)for(int ray=0;ray<6;++ray){
    Mask kill=0;for(int d=-2;d<=1;++d)kill|=sector[p][(ray+d+6)%6];
    for(int e=0;e<E;++e)if(shared[e]&kill)columns[e]|=Column(1)<<(6*p+ray);
  }
  sort(columns.begin(),columns.end());
  Kernel result;result.edges=E;
  result.key.assign(reinterpret_cast<const char*>(columns.data()),columns.size()*sizeof(Column));
  for(int p=0;p<target;++p){
    vector<Mask> single;Mask all=0;
    for(int ray=0;ray<6;++ray){Mask mask=0;
      for(int e=0;e<E;++e)if(columns[e]&(Column(1)<<(6*p+ray)))mask|=Mask(1)<<e;
      single.push_back(mask);all|=mask;
    }
    sort(single.begin(),single.end());single.erase(unique(single.begin(),single.end()),single.end());
    vector<Choice> choices={{0,0,0},{all,2,1}};
    for(Mask mask:single){bool dominated=false;
      for(Mask other:single)if(other!=mask&&(other&mask)==other){dominated=true;break;}
      if(!dominated)choices.push_back({mask,1,0});
    }
    result.choices.push_back(choices);
  }
  return result;
}
static int kernel_minimum(const Kernel& k){
  auto hit=kernel_cache.find(k.key);if(hit!=kernel_cache.end()){++kernel_hits;return hit->second;}
  #ifdef KOBON_NAUTY
  string canonical_key=canonical_kernel_key(k);
  auto canonical_hit=canonical_cache.find(canonical_key);
  if(canonical_hit!=canonical_cache.end()){
    ++kernel_hits;
    if(kernel_cache.size()>=250000)kernel_cache.clear();
    kernel_cache.emplace(k.key,canonical_hit->second);return canonical_hit->second;
  }
  #endif
  ++kernel_misses;
  unordered_map<Mask,int> dp,next;dp.emplace(0,0);
  Mask low=k.edges?(Mask(1)<<k.edges)-1:0;
  for(auto& choices:k.choices){
    next.clear();next.reserve(dp.size()*choices.size());
    for(auto [state,a]:dp){Mask killed=state&low;int d=state>>k.edges;
      for(auto choice:choices){Mask key=(killed|choice.killed)|(Mask(d+choice.d)<<k.edges);
        auto it=next.find(key);if(it==next.end())next.emplace(key,a+choice.a);else it->second=max(it->second,a+choice.a);
      }
    }
    dp.swap(next);
  }
  int best=1000000;
  for(auto [state,a]:dp){int d=state>>k.edges;int destroyed=__builtin_popcountll(state&low);
    int margin=9*target-n-3*(k.edges-destroyed)-4*a+d+(d+1)/2;
    best=min(best,margin);
  }
  if(kernel_cache.size()>=250000)kernel_cache.clear();
  kernel_cache.emplace(k.key,best);
  #ifdef KOBON_NAUTY
  if(canonical_cache.size()>=250000)canonical_cache.clear();
  canonical_cache.emplace(canonical_key,best);
  #endif
  return best;
}
