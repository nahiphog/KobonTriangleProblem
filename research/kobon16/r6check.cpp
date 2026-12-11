#include "word.hpp"
#include "arrangement.hpp"

#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <vector>

using namespace addline;

int main(int argc, char** argv) {
    int n = argc > 1 ? std::atoi(argv[1]) : 9;
    bool verbose = argc > 2 && std::string(argv[2]) == "-v";
    std::string line;
    long long words = 0, hits = 0, triples = 0;
    int best_T = -1, best_r = -1, best_r6_T = -1;
    while (std::getline(std::cin, line)) {
        if (line.empty()) continue;
        ParseResult pr = parse_word(line);
        if (!pr.ok) continue;
        ReplayResult rr = replay(pr.word, n);
        if (!rr.ok) continue;
        const Events& ev = rr.events;
        std::map<std::pair<int,int>, int> ep;
        for (int e = 0; e < static_cast<int>(ev.at.size()); ++e) {
            const std::vector<int>& w = ev.at[e];
            for (std::size_t a = 0; a < w.size(); ++a)
                for (std::size_t b = a + 1; b < w.size(); ++b) {
                    int x = w[a], y = w[b];
                    if (x > y) std::swap(x, y);
                    ep[{x, y}] = e;
                }
        }
        std::vector<std::map<int,int>> pos(n);
        for (int i = 0; i < n; ++i)
            for (int k = 0; k < static_cast<int>(ev.on[i].size()); ++k)
                pos[i][ev.on[i][k]] = k;
        auto event_of = [&](int a, int b) -> int {
            if (a > b) std::swap(a, b);
            auto it = ep.find({a, b});
            return it == ep.end() ? -1 : it->second;
        };
        auto adjacent = [&](int ln, int e1, int e2) -> bool {
            auto i1 = pos[ln].find(e1), i2 = pos[ln].find(e2);
            if (i1 == pos[ln].end() || i2 == pos[ln].end()) return false;
            return std::abs(i1->second - i2->second) == 1;
        };
        int T = 0;
        std::vector<std::array<int,3>> tris;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                for (int k = j + 1; k < n; ++k) {
                    int eij = event_of(i, j), eik = event_of(i, k), ejk = event_of(j, k);
                    if (eij < 0 || eik < 0 || ejk < 0) continue;
                    if (eij == eik || eij == ejk || eik == ejk) continue;
                    if (adjacent(i, eij, eik) && adjacent(j, eij, ejk) &&
                        adjacent(k, eik, ejk)) {
                        ++T;
                        tris.push_back({i, j, k});
                    }
                }
        int maxr = 0;
        for (int e = 0; e < static_cast<int>(ev.at.size()); ++e) {
            if (ev.at[e].size() < 3) continue;
            ++triples;
            int r = 0;
            for (const auto& tr : tris) {
                int cnt = 0;
                for (int a = 0; a < 3; ++a)
                    for (int b = a + 1; b < 3; ++b) {
                        int x = tr[a], y = tr[b];
                        if (x > y) std::swap(x, y);
                        auto it = ep.find({x, y});
                        if (it != ep.end() && it->second == e) ++cnt;
                    }
                if (cnt == 1) ++r;
            }
            maxr = std::max(maxr, r);
        }
        if (T > best_T) { best_T = T; best_r = maxr; }
        if (verbose) std::cout << "T=" << T << " maxr=" << maxr << " " << format_word(pr.word) << "\n";
        if (T >= 19 && maxr >= 6) {
            ++hits;
            best_r6_T = std::max(best_r6_T, T);
            std::cout << "HIT T=" << T << " r=" << maxr << " " << line << "\n";
        }
        ++words;
    }
    std::cerr << "checked " << words << " words, hits " << hits
              << ", best T " << best_T << " r " << best_r << ", best r6 T " << best_r6_T << "\n";
    return 0;
}
