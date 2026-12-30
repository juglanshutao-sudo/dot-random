# 和数位图实验台

需求：MIT 6.006 与 Cornell CS4820 教学均把子集和作为伪多项式动态规划案例。这个原创离线实验把相同可达状态的两种精确表示并列，避免把语言层级的移位合并轮数误当作运行时间。

参考（已检索实际资料）：
- [MIT 6.006 lecture 18](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/lecture-18-dynamic-programming-part-4-rods-subset-sum-pseudopolynomial/)：子集和及伪多项式复杂度。
- [UC Davis ECS122A Subset Sum](https://www.cs.ucdavis.edu/~martel/122a/Subset-sum.pdf)：状态 T[i,j] 的精确可达语义。
- [Cornell CS4820 Subset Sum](https://www.cs.cornell.edu/courses/cs4820/2018fa/lectures/subset_sum.pdf)：非负整数的目标决定问题。

用法：直接打开 index.html，输入 0–96 项整数（0–1000000），上限 T=0–8192，计算；定位最终目标及逐轮结果，可按固定种子生成三类资料。空集合包含和0，权重超过T安全跳过，重复值是不同项。标量倒序更新避免重复使用当前项；位图将上一轮状态左移权重位再合并、截断。全部位逐一交叉验证。图过宽时按列区间聚合，十六进制保留逐位信息。输入修改后旧结果立即清除。

实验：162组（3模式×3项数8/32/96×3上限31/255/2047×6种子），54组8项另外穷举。完整 weights、两个最终位图、真实更新计数见 evidence/experiment.json。全部一致。此次固定集合分布数据：
|模式|案例|目标可达|标量格更新|BigInt移位轮|最终可达数总计|
|---|---:|---:|---:|---:|---:|
|均匀|54|39|1668628|2448|28945|
|6倍数|54|0|952350|2306|4297|
|接近上限|54|13|121943|1125|839|

6的倍数模式没有目标可达，因为三种上限都不是6倍数；该结果是构造性质，不是现实数据结论。不同单位计数不具可比速度；BigInt内部成本随位宽变化，固定打包载荷 ceil((T+1)/8) B 不是 BigInt堆内存。状态轨迹额外空间不计入最终状态载荷。node experiment.cjs 重现全部证据，node --test test.cjs 运行独立穷举与边界测试。

V0：先写模型接口/断言并保存缺模块红记录。V1：实现并真实运行小规模384个种子/分布/规模/边界组合穷举。V2：独立 HTML 用户入口及位图、逐轮、无效输入销毁旧输出。V3：真实离线 Chromium 双宽测试。
