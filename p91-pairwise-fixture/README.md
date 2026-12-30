# P91 配对试验场
有限取值因子的 pairwise fixture 生成器/校验器（区别于决策表：无输出规则，仅覆盖输入值对）。2–6个参数，每2–5唯一值，组合≤10000。名称:值1,值2，名称唯一，值不含 |；每行一个因子。生成算法枚举全候选，每轮贪心选最大新增未覆盖值对，平分时固定枚举顺序；必然覆盖但非最小保证。独立覆盖计数重新列出全集、删除已覆盖值对。可编辑以 | 为分隔的fixture行，报告未覆盖的因子/值对。无跨参数约束，无代码运行，不宣称真实失败覆盖率。
## 需求及三依据
- [NIST Combinatorial Testing FAQ](https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software/faqs) 2-way定义与覆盖数组的用途/局限。
- [NIST SP800-142 Practical Combinatorial Testing](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-142.pdf#page=57) 用覆盖数组构造测试配置。
- [NIST Beyond Pairwise](https://www.nist.gov/publications/practical-combinatorial-testing-beyond-pairwise) 2-way覆盖不足以证明不存在涉及更高阶交互的故障。
## V0–V3
V0 先测试二元、混合取值、缺失/重复与确定性；V1 贪心覆盖与重新检查；V2 可编辑fixture、缺失表、导出；V3 Chromium真实输入且Python对导出CSV独立枚举验证、缺失/错误/手机离线，作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
