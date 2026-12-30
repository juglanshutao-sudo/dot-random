# 滚动指印实验台

需求证据：MIT 6.006 算法课程将滚动哈希用于精确子串搜索，明确同哈希必须逐字符确认；Princeton COS226 将 KMP 和 Rabin–Karp 并讲；MIT 6.047 把精确匹配作为序列查找基础。本原创离线系统测试两算法全位置输出，展示人为碰撞与实际字符核验数。

已查阅参考：
- [MIT 6.006 Recitation 06: Rolling Hash](https://courses.csail.mit.edu/6.006/spring11/rec/rec06.pdf)
- [Princeton COS226 Substring Search](https://www.cs.princeton.edu/courses/archive/spr09/cos226/lectures/18SubstringSearch-2x2.pdf)
- [MIT 6.047 Lecture 3 Sequence Alignment](https://web.mit.edu/6.047/book-2012/Lecture03_SequenceAlignment/Lecture03_SequenceAlignment_standalone.pdf)

直接打开 index.html，文本≤2048码点，模式1–128码点；码点计数，不做Unicode规范化或字素处理。基数257、码点+1，q=3/5/17/101/1000003，使用模算术滚动，乘积远小于 JS 精确整数上限。哈希相同才核验所有字符，拒绝碰撞；KMP 前缀表构建与扫描均显式计数，保留重叠结果。空文本及模式大于文本允许；空模式拒绝。文字输入修改立即失效。不是密码学散列，哈希次数和字符检查单位不同，不声称真实执行速度。

216个固定样本（3分布×3文本长度32/128/1024×2模式4/16×3模数×4种子），同一文本/模式跨模数复用，逐索引用朴素算法确认，实验脚本输出真实原始文本、模式、计数和命中位置。汇总：
|q|候选|碰撞拒绝|核验字符比较|KMP前缀比较|KMP搜索比较|
|---:|---:|---:|---:|---:|---:|
|3|21610|18506|131569|882|39382|
|101|3185|81|30824|882|39382|
|1000003|3104|0|30728|882|39382|

各72组、27768哈希窗口检查、3104个真命中。零碰撞仅指本批样本，非普遍保证。node experiment.cjs 可复现完整记录；node --test test.cjs 复验。V0先写测试（缺模块红），V1真实运行1080组合与边界，V2单文件真实交互，V3真实双宽离线浏览器。
