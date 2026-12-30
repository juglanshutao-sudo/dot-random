# 前缀积木树
1起索引、点增量、前缀0合法、闭区间差。每bit[i]覆盖[i−lowbit(i)+1,i]，图为真实值和区间；查询/更新路径高亮，区间差加减分别标色。模型1–64项、单项整数±1e6，界面1–20；整数和在安全范围，负数允许。非prefix lower bound。
## 验证
手算[1..8]更新5,+10路径5→6→8；前缀7=38、区间4..6=25。100种子×100更新，每步直接数组和oracle、每个树槽真实覆盖和以及区间差独立检查。拒绝非法更新而不改变数组。3组Node、真实双宽浏览器。
## 参照/需求
- Illinois Fenwick transcript https://courses.grainger.illinois.edu/cs491cap/fa2019/transcripts/fenwick-trees/ ：LSOne 更新和查询。
- UW Madison ICPC https://pages.cs.wisc.edu/~dieter/ICPC/25-26/dsstring/dsstring.html ：公开区间查询/更新教学需求。
- TJHSST Binary Indexed Trees https://activities.tjhsst.edu/sct/lectures/anrd/240_Binary_Indexed_Trees_%28Fenwick_Trees%29.pdf ：区间拆分、练习。
## 迭代
V0先写测试失败；V1真实模型与直接数组oracle；V2区间图和表、路径高亮；V3输入与索引校验、离线实操双宽。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
