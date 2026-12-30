# 圆周率采样场
打开 index.html，种子0–2^32−1、m=8/16/32/64；每法m²真实点，独立均匀伪随机在单位正方形采样；分层每个等面积小格一个随机点，依据同一圆内判定估π=4hits/N。两法用确定性Mulberry32，分层种子由seed xor常数生成，不能视为数学独立随机源，结果可复现。每格面积相同，没有改变权重。固定实验只是本例非普遍保证。
## 实验
64种子×3网格，共192对样本估计；原始种子、N、命中、π估计、带符号误差记录与每种网格seed0全坐标保存 evidence/experiment.json，node experiment.cjs复现。m8/16/32的RMSE均匀 .21467/.11441/.05476，分层 .08730/.02876/.01095；分层严格胜43/53/55（其余平或败）。P95为最近秩统计。30种子独立几何判定及每格唯一验证。
## 参照
- Cornell Monte Carlo notes https://www.cs.cornell.edu/courses/cs5630/2026sp/notes/monte-carlo-notes.pdf ：等面积分层。
- Duke STA663 https://people.duke.edu/~ccc14/sta-663-2020/notebooks/S14D_Monte_Carlo_Integration.html ：几何命中估积分。
- Veach Stanford thesis https://graphics.stanford.edu/papers/veach_thesis/thesis-bw.pdf ：独立采样、方差概念。
## 迭代
V0先写几何/预算/每格测试失败；V1真实模型和192对实验；V2散点、实测命中与误差表；V3参数失效、真实离线双宽操作。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独立评审。
