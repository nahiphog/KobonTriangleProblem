// Block every kernel dominated by a checked nonnegative kernel.
// Presence and per-choice survival are monotone coordinates for the objective.
#define main exact_enumeration_unused_main
#include "sign_core_enum.cpp"
#undef main
struct SurvivalRow{array<int,3>edge;int present;vector<int>alive;};
struct GateBuilder{
 CaDiCaL::Solver&solver;ostream&out;int next;map<pair<int,int>,int>cache;long long clauses=0;
 GateBuilder(CaDiCaL::Solver&s,ostream&o,int n):solver(s),out(o),next(n){}
 void add(initializer_list<int>xs){for(int x:xs){solver.add(x);out<<x<<' ';}solver.add(0);out<<"0\n";++clauses;}
 int conjunction(int a,int b){
  if(a==-1||b==-1||a==-b)return -1;if(a==1)return b;if(b==1||a==b)return a;
  if(a>b)swap(a,b);auto key=make_pair(a,b);auto it=cache.find(key);if(it!=cache.end())return it->second;
  int z=++next;add({-z,a});add({-z,b});add({z,-a,-b});solver.freeze(z);cache[key]=z;return z;
 }
 int disjunction(int a,int b){return -conjunction(-a,-b);}
 int threshold(vector<int>xs,int k){
  sort(xs.begin(),xs.end());vector<int>state(k+1,-1);state[0]=1;
  for(int x:xs){vector<int>nextstate=state;for(int j=1;j<=k;++j)nextstate[j]=disjunction(state[j],conjunction(state[j-1],x));state.swap(nextstate);}
  return state[k];
 }
};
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
 ofstream definitions(output+".definitions");GateBuilder gates(solver,definitions,nv);
 ofstream models(output+".models.jsonl"),blocks(output+".blocks");long long checked=0,literals=0;int status=0,minimum=1000000;map<int,long long>hist;
 while(!timer.terminate()){
  status=solver.solve();if(status!=10)break;string signs;
  for(auto r:rows){int s=(solver.val(r.p)>0)-(solver.val(r.m)>0);set_sign(r.a,r.b,r.c,s);signs.push_back(s>0?'+':s<0?'-':'0');}
  Kernel kernel=sign_kernel();int margin=kernel_minimum(kernel);minimum=min(minimum,margin);++hist[margin];++checked;
  if(margin<0){models<<"{\"margin\":"<<margin<<",\"signs\":\""<<signs<<"\"}\n";break;}
  set<int>clause;vector<int>absent;
  for(auto r:projection){Mask owners=actualOwners[r.edge];bool present=__builtin_popcountll(owners)==2;
   if((solver.val(r.present)>0)!=present)throw runtime_error("presence mismatch");
   if(!present)absent.push_back(r.present);
   else for(int j=0;j<6*target;++j){bool alive=!(owners&actualKills[j]);if((solver.val(r.alive[j])>0)!=alive)throw runtime_error("survival mismatch");if(!alive)clause.insert(r.alive[j]);}
  }
  clause.erase(-1);for(int lit:clause)if(solver.val(lit)>0)throw runtime_error("block does not reject witness");
  int budget=margin/3,gate=gates.threshold(absent,budget+1);clause.insert(gate);clause.erase(-1);
  if(clause.count(1))throw runtime_error("true threshold clause");
  models<<"{\"margin\":"<<margin<<",\"signs\":\""<<signs<<"\",\"extra_budget\":"<<budget<<",\"threshold\":"<<gate<<"}\n";
  for(int lit:clause){solver.add(lit);blocks<<lit<<' ';}solver.add(0);blocks<<"0\n";literals+=clause.size();
  if(checked%100==0){models.flush();blocks.flush();definitions.flush();cerr<<"{\"checked\":"<<checked<<",\"minimum\":"<<minimum<<",\"average_clause\":"<<double(literals)/checked<<"}\n";}
 }
 cout<<"{\"complete\":"<<(status==20?"true":"false")<<",\"checked\":"<<checked<<",\"minimum\":"<<minimum<<",\"status\":"<<status<<",\"histogram\":{";
 bool first=true;for(auto[m,c]:hist){if(!first)cout<<',';first=false;cout<<'"'<<m<<"\":"<<c;}cout<<"}}\n";
}
