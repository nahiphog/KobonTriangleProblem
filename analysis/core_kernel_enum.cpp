// Exhaustive canonical wiring words with a specified number of triple crossings.
// All other crossings are simple; every wire must meet a triple crossing.
// This includes nonstretchable pseudoline cores, a safe enlargement for bounds.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
struct Event { int g,m; array<int,3> lines; };
int n, target=4, perm[10], dirty[10];
uint64_t nodes=0, found=0, limit=0;
vector<Event> word;
ofstream out;
bool stopped=false;
auto started=chrono::steady_clock::now();
#include "core_kernel.hpp"
int shard=0,shards=1;uint64_t prefix_index=0;double max_seconds=0;
void emit(){
  ++found;if(connected_only&&!connected_core()){++disconnected_cores;return;}
  auto kernel=make_kernel();int margin=kernel_minimum(kernel);++kernel_hist[margin];
  if(margin<kernel_min){
    kernel_min=margin;out<<"{\"margin\":"<<margin<<",\"word\":[";
    for(size_t i=0;i<word.size();++i){if(i)out<<",";out<<"["<<word[i].g<<","<<word[i].m<<"]";}
    out<<"]}\n";out.flush();
    cerr<<"new minimum="<<margin<<" cores="<<found<<"\n";
  }
}
void search(int done,int triples,int previous){
  if(stopped)return;
  if(limit && nodes>=limit){stopped=true;return;}
  ++nodes;
  if(max_seconds && (nodes&65535)==0 && chrono::duration<double>(chrono::steady_clock::now()-started).count()>=max_seconds){stopped=true;return;}
  if(word.size()==6 && (prefix_index++%shards)!=(uint64_t)shard)return;
  if((nodes&((1ULL<<24)-1))==0){
    double seconds=chrono::duration<double>(chrono::steady_clock::now()-started).count();
    cerr<<"nodes="<<nodes<<" cores="<<found<<" seconds="<<seconds<<"\n";
  }
  int remaining=n*(n-1)/2-done, need=target-triples, uncovered=0;
  for(int i=0;i<n;++i)uncovered+=!dirty[i];
  if(remaining<3*need || uncovered>3*need)return;
  if(!remaining){if(!need && !uncovered)emit();return;}
  // A still-uncovered wire requires at least two future pair crossings.
  for(int i=0;i<n;++i)if(!dirty[perm[i]]){
    int degree=0;
    for(int j=0;j<i;++j)degree+=perm[j]<perm[i];
    for(int j=i+1;j<n;++j)degree+=perm[i]<perm[j];
    if(degree<2)return;
  }
  for(int m=2;m<=3;++m){
    if(m==3 && !need)continue;
    for(int g=max(0,previous-m+1);g+m<=n;++g){
      bool ascending=true;
      for(int j=g;j+1<g+m;++j)ascending &= perm[j]<perm[j+1];
      if(!ascending)continue;
      Event e{g,m,{0,0,0}};
      for(int j=0;j<m;++j){e.lines[j]=perm[g+j];if(m==3)++dirty[e.lines[j]];}
      word.push_back(e);reverse(perm+g,perm+g+m);
      search(done+m*(m-1)/2,triples+(m==3),g);
      reverse(perm+g,perm+g+m);word.pop_back();
      if(m==3)for(int j=0;j<m;++j)--dirty[e.lines[j]];
      if(stopped)return;
    }
  }
}
int main(int argc,char**argv){
  if(argc<3){cerr<<"usage: four_core_enum n output.jsonl [maxnodes] [triplepoints]\n";return 1;}
  n=atoi(argv[1]);if(n<6 || n>10)return 1;
  if(argc>3)limit=strtoull(argv[3],nullptr,10);
  if(argc>4)target=atoi(argv[4]);
  if(target<1 || target>n*(n-1)/6)return 1;
  if(argc>5)shard=atoi(argv[5]);if(argc>6)shards=atoi(argv[6]);if(argc>7)max_seconds=atof(argv[7]);
  if(argc>8)connected_only=atoi(argv[8])!=0;
  if(shards<1||shard<0||shard>=shards)return 1;
  out.open(argv[2]);if(!out)return 1;
  for(int i=0;i<n;++i)perm[i]=i;
  search(0,0,-1);out.close();
  double seconds=chrono::duration<double>(chrono::steady_clock::now()-started).count();
  cout<<"{\"n\":"<<n<<",\"nodes\":"<<nodes<<",\"cores\":"<<found
      <<",\"complete\":"<<(stopped?"false":"true")<<",\"seconds\":"<<seconds<<",\"triple_points\":"<<target
      <<",\"shard\":"<<shard<<",\"shards\":"<<shards<<",\"minimum\":"<<kernel_min
      <<",\"cache_hits\":"<<kernel_hits<<",\"cache_misses\":"<<kernel_misses
      <<",\"connected_only\":"<<(connected_only?"true":"false")<<",\"disconnected_cores\":"<<disconnected_cores<<",\"histogram\":{";
  bool first=true;for(auto [margin,count]:kernel_hist){if(!first)cout<<",";first=false;cout<<"\""<<margin<<"\":"<<count;}cout<<"}}\n";
  return stopped?2:0;
}
