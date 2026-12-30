# 偏好与数量（P224）
双击 index.html。区别早期P63：核心不完整/非互惠偏好和稳定匹配与最大基数反例。两侧独立1–12个虚构对象、严格偏好无并列、未列即不可接受；Gale–Shapley左侧提议，右侧暂留并释放旧提议者；独立实际增广路算法求双方接受下最大基数（不保证稳定）。默认反例为稳定匹配1，最大基数2。500组随机偏好独立阻塞对枚举、最大基数穷举核验。教学，不用于现实人事。
参考：Roth严格不完整偏好及延迟接受 https://web.stanford.edu/~alroth/papers/Gale%2520and%2520Shapley.pdf；Stanford SEP社会程序的稳定匹配 https://plato.stanford.edu/entries/social-procedures/；MATCHUP2015 论文集关于阻塞对和不完整列表 https://www.dcs.gla.ac.uk/research/algorithms/MATCHUP2015/proceedings.pdf。
V0 独立反例与穷举测试先红；V1 实现两个算法和阻塞对检查；V2 双图和逐提议记录；V3 双宽浏览器完整/不完整/空列表/拒绝及编辑清旧状态。node build.cjs；node --test test.cjs；CHROME_BIN 指定浏览器 python browser_test.py。
