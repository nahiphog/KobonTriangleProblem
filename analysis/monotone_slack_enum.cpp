// Block every kernel dominated by a checked nonnegative kernel.
// Presence and per-choice survival are monotone coordinates for the objective.
#define main exact_enumeration_unused_main
#include "sign_core_enum.cpp"
#undef main
struct SurvivalRow{array<int,3>edge;int present;vector<int>alive;};
int main(int argc,char**argv){
 if(argc!=4)return 1;string base=argv[1],output=argv[2];int seconds=atoi(argv[3]);
 ifstream cfg(base+".config");cfg>>n>>target;if(n>10||target>16||!cfg)throw runtime_error("bad config");
 for(auto& row:pairpoint)fill(begin(row),end(row),-1);
 for(int p=0;p<target;++p){array<int,3>tri;for(int&i:tri)cfg>>i;triples.push_back(tri);for(int i=0;i<3;++i)for(int j=i+1;j<3;++j)pairpoint[tri[i]][tri[j]]=pairpoint[tri[j]][tri[i]]=p;}
 int next=target;for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)if(pairpoint[i][j]<0)pairpoint[i][j]=pairpoint[j][i]=next++;
 vector<SignRow>rows;SignRow row;set<int>variables;
 while(cfg>>row.a>>row.b>>row.c>>row.p>>row.m){rows.push_back(row);for(int v:{row.p,row.m})if(abs(v)>1)variables.insert(abs(v));}
 ifstream input(base+".monotone");int count;input>>count;vector<SurvivalRow>projection;
 for(int i=0;i<count;++i){SurvivalRow r;input>>r.edge[0]>>r.edge[1]>>r.edge[2]>>r.present;r.alive.resize(6*target);for(int&v:r.alive)input>>v;projection.push_back(r);for(int v:r.alive)if(abs(v)>1)variables.insert(abs(v));if(abs(r.present)>1)variables.insert(abs(r.present));}
 if(!input)throw runtime_error("bad monotone projection");
 CaDiCaL::Solver solver;solver.set("quiet",1);int nv;const char*error=solver.read_dimacs((base+".cnf").c_str(),nv);if(error)throw runtime_error(error);for(int v:variables)solver.freeze(v);
 Timed timer;timer.end=chrono::steady_clock::now()+chrono::seconds(seconds);solver.connect_terminator(&timer);
 ofstream models(output+".models.jsonl"),blocks(output+".blocks");long long checked=0,literals=0;int status=0,minimum=1000000;map<int,long long>hist;
 while(!timer.terminate()){
  status=solver.solve();if(status!=10)break;string signs;
  for(auto r:rows){int s=(solver.val(r.p)>0)-(solver.val(r.m)>0);set_sign(r.a,r.b,r.c,s);signs.push_back(s>0?'+':s<0?'-':'0');}
  Kernel kernel=sign_kernel();int margin=kernel_minimum(kernel);minimum=min(minimum,margin);++hist[margin];++checked;
  vector<int>absent;for(int i=0;i<(int)projection.size();++i)if(__builtin_popcountll(actualOwners[projection[i].edge])!=2)absent.push_back(i);
  set<int>free_edges;
  if(margin>=3&&!absent.empty())for(int j=0;j<min(margin/3,(int)absent.size());++j)free_edges.insert(absent[(checked+j)%absent.size()]);
  models<<"{\"margin\":"<<margin<<",\"signs\":\""<<signs<<"\",\"free_edges\":[";
  bool comma=false;for(int e:free_edges){if(comma)models<<',';comma=true;models<<e;}models<<"]}\n";
  if(margin<0)break;
  set<int>clause;int projection_index=-1;
  for(auto r:projection){++projection_index;Mask owners=actualOwners[r.edge];bool present=__builtin_popcountll(owners)==2;
   if((solver.val(r.present)>0)!=present)throw runtime_error("presence mismatch");
   if(!present){if(!free_edges.count(projection_index))clause.insert(r.present);}
   else for(int j=0;j<6*target;++j){bool alive=!(owners&actualKills[j]);if((solver.val(r.alive[j])>0)!=alive)throw runtime_error("survival mismatch");if(!alive)clause.insert(r.alive[j]);}
  }
  clause.erase(-1);if(clause.count(1))throw runtime_error("true blocking literal");
  for(int lit:clause)if(solver.val(lit)>0)throw runtime_error("block does not reject witness");
  for(int lit:clause){solver.add(lit);blocks<<lit<<' ';}solver.add(0);blocks<<"0\n";literals+=clause.size();
  if(checked%100==0){models.flush();blocks.flush();cerr<<"{\"checked\":"<<checked<<",\"minimum\":"<<minimum<<",\"average_clause\":"<<double(literals)/checked<<"}\n";}
 }
 cout<<"{\"complete\":"<<(status==20?"true":"false")<<",\"checked\":"<<checked<<",\"minimum\":"<<minimum<<",\"status\":"<<status<<",\"histogram\":{";
 bool first=true;for(auto[m,c]:hist){if(!first)cout<<',';first=false;cout<<'"'<<m<<"\":"<<c;}cout<<"}}\n";
}
