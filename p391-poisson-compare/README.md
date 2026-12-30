# 蓝噪点阵实验
单位正方形[0,1)²，同四固定种子、半径.06/.10/.16和候选预算400/1200，共24成对实验。两法共享首点与网格cell=r/√2，邻格±2逐实际点平方距离检验；全域dart均匀撒候选，Bridson随机活动点、环面积均匀r√(1+3U)，每次最多30候选再移除活动点，可因active-empty提前终止。记录实际接受数/尝试数（含首点）、域外/太近拒绝、实际网格查询/距离检验/活动点移除、最小间距/21×21固定网格覆盖最大及均值。不同点数不作等密度比较；预算相同是上限、可提前结束，计数非实际耗时。可证伪假设两法均满足最小距离、Bridson在有限样本均接受更多/覆盖更优；不推广全部分布与感知。raw JSON gzip+解压SHA，node generate_data.cjs、python verify_raw.py，CSV8小数。
- [Bridson 2007原始论文](https://www.cs.ubc.ca/~rbridson/docs/bridson-siggraph07-poissondisk.pdf#page=1)
- [SciPy PoissonDisk公开接口和候选边界](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.qmc.PoissonDisk.html)
- [Wolfram公开网格+活动列表演示](https://demonstrations.wolfram.com/PoissonDiskSampling/)
V0红；V1两算法及独立Python全部点对/覆盖；V2图和CSV；V3共享锁双宽24实际操作及下载。node --test test.cjs；python build.py；flock /workspace/shared/dot-random-b25-author-chrome.lock env CHROME_BIN=实际 Chromium python browser_test.py。
