# 凸包步数实验台
6分布（均匀、聚簇、多重复、全共线、全凸抛物线、重复单点）×3固定种子×3规模24/40/60，共54样本。共享整数去重，规范只保留极点。Monotone Chain固定归并排序计字典序比较，上下链每调用叉积计；Jarvis March寻找最左点计字典序比较，扫描候选每调用叉积计，零叉积实际距离比较单列；Map去重、输出排序及oracle不计，单位不等价、不是耗时benchmark。独立真值穷举支撑线：每对点检查其它点不能分布两侧，若共线不得超过端点，采全部端点；处理单/零点。可证伪假设两法同极点、单调链在所有样本叉积更少（允许反例）。原始点、各算法极点、精确计数、真值 raw.json.gz+解压SHA ledger，node generate_data.cjs复现；CSV总览。
- [UIUC computational geometry convex hull notes](https://jeffe.cs.illinois.edu/teaching/compgeom/notes/14-convexhull.pdf#page=2)
- [Berkeley convex hull](https://persson.berkeley.edu/Programming_for_Mathematical_Applications/content/Computational_Geometry/Convex_Hull.html)
- [UPC discrete geometry hull](https://dccg.upc.edu/wp-content/uploads/2024/11/3-DAG-Convex-Hull-2D.pdf#page=67)
V0先红全分布和边共线；V1两算法/支撑线oracle/计数；V2双图和统计；V3双宽全54实际选择及CSV。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。

实测 54/54 一致，MC较少叉积 36，JM较少 0。
