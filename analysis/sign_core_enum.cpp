// Complete projected SAT model enumeration, with exact local charge DP.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
#include <cadical.hpp>
using namespace std;
struct Event{int g,m;array<int,3> lines;};
int n,target;vector<Event> word;
#include "core_kernel.hpp"
struct Timed:CaDiCaL::Terminator{
 chrono::steady_clock::time_point end;
 bool terminate()override{return chrono::steady_clock::now()>=end;}
};
struct SignRow{int a,b,c,p,m;};
struct Face{array<int,3> lines,points;};
struct Projection{array<int,3> edge;int present;vector<int>kills;};
int chi[11][11][11],pairpoint[10][10];
vector<array<int,3>> triples;
map<array<int,3>,Mask> actualOwners;vector<Mask>actualKills;
void set_sign(int a,int b,int c,int s){
 chi[a][b][c]=chi[b][c][a]=chi[c][a][b]=s;
 chi[b][a][c]=chi[a][c][b]=chi[c][b][a]=-s;
}
int eval(int a,int b,int l){return chi[a][b][l]*chi[a][b][n];}
Kernel sign_kernel(){
 vector<Face> faces;map<array<int,3>,Mask> owners;
 for(int a=0;a<n;++a)for(int b=a+1;b<n;++b)for(int c=b+1;c<n;++c){
  if(!chi[a][b][c])continue;bool valid=true;
  for(int l=0;l<n&&valid;++l){if(l==a||l==b||l==c)continue;
   int x=eval(a,b,l),y=eval(a,c,l),z=eval(b,c,l);
   if(min({x,y,z})<0&&max({x,y,z})>0)valid=false;
  }
  if(!valid)continue;if(faces.size()>=63)throw runtime_error("too many faces");
  int p=pairpoint[a][b],q=pairpoint[a][c],r=pairpoint[b][c];
  Mask bit=Mask(1)<<faces.size();faces.push_back({{a,b,c},{p,q,r}});
  owners[{a,min(p,q),max(p,q)}]|=bit;
  owners[{b,min(p,r),max(p,r)}]|=bit;
  owners[{c,min(q,r),max(q,r)}]|=bit;
 }
 vector<Mask> shared;
 actualOwners=owners;actualKills.assign(6*target,0);
 for(auto [edge,fs]:owners){int count=__builtin_popcountll(fs);
  if(count>2)throw runtime_error("more than two faces on an edge");
  if(count==2)shared.push_back(fs);
 }
 if(shared.size()>55)throw runtime_error("too many shared edges");
 vector<Column> columns(shared.size(),0);
 for(int p=0;p<target;++p){int option=0;
  for(int h:triples[p])for(int direction:{1,-1}){
   int ref=triples[p][0]==h?triples[p][1]:triples[p][0];Mask kill=0;
   for(int f=0;f<(int)faces.size();++f){auto face=faces[f];
    if(find(face.points.begin(),face.points.end(),p)==face.points.end())continue;
    bool destroy=find(face.lines.begin(),face.lines.end(),h)==face.lines.end();
    if(!destroy){int closing=-1;for(int l:face.lines)if(find(triples[p].begin(),triples[p].end(),l)==triples[p].end())closing=l;
     if(closing<0)throw runtime_error("missing closing line");destroy=eval(h,closing,ref)==direction;
    }
    if(destroy)kill|=Mask(1)<<f;
   }
   actualKills[6*p+option]=kill;
   for(int e=0;e<(int)shared.size();++e)if(shared[e]&kill)columns[e]|=Column(1)<<(6*p+option);
   ++option;
  }
 }
 sort(columns.begin(),columns.end());Kernel result;result.edges=shared.size();
 result.key.assign(reinterpret_cast<const char*>(columns.data()),columns.size()*sizeof(Column));
 for(int p=0;p<target;++p){vector<Mask> singles;Mask all=0;
  for(int choice=0;choice<6;++choice){Mask mask=0;
   for(int e=0;e<(int)columns.size();++e)if(columns[e]&(Column(1)<<(6*p+choice)))mask|=Mask(1)<<e;
   singles.push_back(mask);all|=mask;
  }
  sort(singles.begin(),singles.end());singles.erase(unique(singles.begin(),singles.end()),singles.end());
  vector<Choice> options={{0,0,0},{all,2,1}};
  for(Mask mask:singles){bool dominated=false;for(Mask other:singles)if(other!=mask&&(other&mask)==other)dominated=true;
   if(!dominated)options.push_back({mask,1,0});
  }
  result.choices.push_back(options);
 }
 return result;
}
int main(int argc,char**argv){
 if(argc!=5)return 1;string base=argv[1],output=argv[2];int seconds=atoi(argv[3]);long long limit=atoll(argv[4]);
 ifstream cfg(base+".config");cfg>>n>>target;if(n>10||target>16||!cfg)throw runtime_error("bad config");
 for(auto& row:pairpoint)fill(begin(row),end(row),-1);
 for(int p=0;p<target;++p){array<int,3> tri;for(int&i:tri)cfg>>i;triples.push_back(tri);
  for(int i=0;i<3;++i)for(int j=i+1;j<3;++j)pairpoint[tri[i]][tri[j]]=pairpoint[tri[j]][tri[i]]=p;
 }
 int next=target;for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)if(pairpoint[i][j]<0)pairpoint[i][j]=pairpoint[j][i]=next++;
 vector<SignRow> rows;set<int> vars;SignRow row;
 while(cfg>>row.a>>row.b>>row.c>>row.p>>row.m){rows.push_back(row);if(abs(row.p)>1)vars.insert(abs(row.p));if(abs(row.m)>1)vars.insert(abs(row.m));}
 CaDiCaL::Solver solver;solver.set("quiet",1);int variable_count;const char*error=solver.read_dimacs((base+".cnf").c_str(),variable_count);if(error)throw runtime_error(error);
 vector<Projection> projection;ifstream proj(base+".projection");bool projected=bool(proj);
 if(projected){int count;proj>>count;for(int i=0;i<count;++i){Projection r;proj>>r.edge[0]>>r.edge[1]>>r.edge[2]>>r.present;r.kills.resize(6*target);for(int&v:r.kills)proj>>v;projection.push_back(r);}
  if(!proj)throw runtime_error("bad projection config");
  for(auto&r:projection){if(abs(r.present)>1)solver.freeze(abs(r.present));for(int v:r.kills)if(abs(v)>1)solver.freeze(abs(v));}
 }
 for(int v:vars)solver.freeze(v);
 Timed timer;timer.end=chrono::steady_clock::now()+chrono::seconds(seconds);solver.connect_terminator(&timer);
 ofstream models(output+".models.jsonl"),blocks(output+".blocks");long long count=0;int status=0,minimum=1000000;map<int,long long>hist;
 while(!timer.terminate()&&(!limit||count<limit)){
  status=solver.solve();if(status!=10)break;string signs;
  // CaDiCaL val(lit) has positive sign iff that signed literal is true.
  for(auto r:rows){int s=(solver.val(r.p)>0)-(solver.val(r.m)>0);set_sign(r.a,r.b,r.c,s);signs.push_back(s>0?'+':s<0?'-':'0');}
  auto kernel=sign_kernel();int margin=kernel_minimum(kernel);minimum=min(minimum,margin);++hist[margin];++count;
  models<<"{\"margin\":"<<margin<<",\"signs\":\""<<signs<<"\"}\n";
  set<int> blocking=vars;
  if(projected){blocking.clear();for(auto&r:projection){Mask mask=actualOwners[r.edge];bool present=__builtin_popcountll(mask)==2;
    if((solver.val(r.present)>0)!=present)throw runtime_error("projection presence mismatch");
    if(abs(r.present)>1)blocking.insert(abs(r.present));
    if(present)for(int j=0;j<6*target;++j){if((solver.val(r.kills[j])>0)!=bool(mask&actualKills[j]))throw runtime_error("projection deletion mismatch");if(abs(r.kills[j])>1)blocking.insert(abs(r.kills[j]));}
  }}
  vector<int> block;for(int v:blocking)block.push_back(solver.val(v)>0?-v:v);
  for(int lit:block){solver.add(lit);blocks<<lit<<' ';}solver.add(0);blocks<<"0\n";
  if(count%1000==0){models.flush();blocks.flush();cerr<<"{\"models\":"<<count<<",\"minimum\":"<<minimum<<"}\n";}
  if(margin<0)break;
 }
 cout<<"{\"complete\":"<<(status==20?"true":"false")<<",\"models\":"<<count<<",\"minimum\":"<<minimum<<",\"status\":"<<status<<",\"cache_hits\":"<<kernel_hits<<",\"cache_misses\":"<<kernel_misses<<",\"histogram\":{";
 bool first=true;for(auto [m,c]:hist){if(!first)cout<<',';first=false;cout<<'"'<<m<<"\":"<<c;}cout<<"}}\n";
}
