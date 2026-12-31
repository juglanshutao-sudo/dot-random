# 不同子序列计数
真实研究需求：区分结果串而非下标组合，研究复杂度与序列组合学；不同于P655最长回文子序列及给定目标匹配次数。
- https://research.vu.nl/en/publications/algorithms-for-subsequence-combinatorics/ 不同子序列组合研究。
- https://www.rahmannlab.de/research/subseqcomb.html 原作者研究说明及需求。
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5621607/ 相关工作明确重复字符扣除递推。
0–256 Unicode码点，不做归一化，区分空白大小写；BigInt精确数，含空串和非空分别输出。旧末字符类别被新类别覆盖，按字符编码避免重复。
V0先行独立子集枚举、缺模块红；V1 480个长度0–15确定性混合码点字符串全部子集枚举去重、每个末字符数核对，加256互异和全重复BigInt边界；V2展示前缀递推和末字符类别；V3真实双宽离线，Unicode、空串、BigInt大数、非法上界、陈旧清除。
复现 node test.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
