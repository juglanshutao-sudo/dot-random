# P331 分片汇流实验
预排序合成日志分片，总序(timestamp,shard,seq)，heap二叉上浮下沉、pairwise相邻平衡轮，精确稳定 ties。仅统计各自实际三元比较函数调用，生成排序不计；heap peak活跃头与pairwise每次merge产生条数不等同内存字节。未计时，不声称性能。模型每片最多100，1–16片（可空）。
## 需求/核实参照
- [Python heapq.merge](https://docs.python.org/3/library/heapq.html)：真实多文件时间戳日志合并用途。
- [NIST k-way merge](https://xlinux.nist.gov/dads/HTML/kwaymerge.html)：多路已排序流目标。
- [NIST merge](https://xlinux.nist.gov/dads/HTML/merge.html)：总序两路合并。
## V0–V3
V0红测，V1实际算法计数，V2对照图、完整输入与导出，V3真实288组合+独立Python全序重放及Chrome操作。12 seeds×3 k(2,5,16)×2 lengths(16,64)×4 types（interleaved,disjoint,ties,uneven）。同批输入，均已排序，原始 evidence/experiment.json；node experiment.cjs; python oracle.py。实际比较：
interleaved 72 heap fewer 0 pair fewer 48 ties 24 avg comparisons heap/pair 1963.0972222222222 1039.8472222222222
disjoint 72 heap fewer 0 pair fewer 48 ties 24 avg comparisons heap/pair 1379.6666666666667 546.6666666666666
ties 72 heap fewer 0 pair fewer 48 ties 24 avg comparisons heap/pair 2215.4444444444443 986.2222222222222
uneven 72 heap fewer 0 pair fewer 48 ties 24 avg comparisons heap/pair 377.8611111111111 205.84722222222223
此实现的heap普通pop再push（未采用replace优化），pairwise固定输入顺序，不代表所有实现胜负。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
