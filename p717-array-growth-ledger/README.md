# P717 动态数组扩容账本

同一操作序列，比较倍增、1.5 倍与固定块扩容的复制成本。直接双击 index.html，全离线，无依赖。

## 范围及需求
用于学习数组扩容为何有摊还成本及空间权衡。本项目假设每次扩容复制全部活元素、不缩容，不声称任何语言的真实扩容策略或时间测量。增长从0跃为1（固定块跃为4）。逐行对照容量与复制数，不把保留容量当作实际字节。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://ocw.mit.edu/courses/6-046j-introduction-to-algorithms-sma-5503-fall-2005/0a02bc84e917b9aeddaf69c8dc151a6f_lec13.pdf —— 动态表摊还分析
- https://doc.rust-lang.org/std/vec/struct.Vec.html —— 长度、容量、分配与不保证策略
- https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/ArrayList.html —— 自动扩容和摊还复杂度

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：+24 -16 +20 -10 +15

作者自验不能代替独立评审。

## 有限样本探索
执行 node experiment.cjs。64/128/256 连续追加比较两种几何增长及固定块；另外两组含删除与反复振荡。原始输出见 evidence/experiment.log。对于连续追加，几何增长的累计复制由几何级数限制；固定块策略每四个追加复制更长的前缀，因此有限规模复制数增长更快。在这个无缩容模型下，删除后的冗余容量可能保留；若重新追加但未超过保留容量，不发生复制。比较仅限规则和样本，不外推实测吞吐、延迟、实际分配器或 GC。
