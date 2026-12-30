# P283 断行代价实验室
探索：逐行最大填充贪心是否最小整段平方余量？ASCII单词、固定单位宽与1空格、不超宽、保持顺序；行代价(宽−实际长度)^2，末行免费/计费可切换；DP从尾逆序枚举下一断点，平局选最早断点。只优化声明的度量，不声称美学/专业TeX；不做断字、真实字体/CJK。每行宽5–80，1–200词。
## 实验
12种子×3宽度[12/20/32]×3词长族(short/varied/lopsided)×2词数[12/40]×2末行规则=432组。保存真实原始词/断点/成本/候选检查数（含首个放不下），不等同耗时；不泛化现实频率。216小组Python穷举2^11全部断点子集，216大组独立正向最短路径，验证全432合法与最优。分组统计严格改善、成本、操作量。
## 需求及核实参照
- [MIT 6.006 text justification](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/3081465d1ec6840ddc2be9f6beb4b3f4_MIT6_006F11_lec20_orig.pdf#page=3)：真实算法课贪心/DP行坏度。
- [MIT 2020 6.006 recitation](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/6022dc36557c5e5df2ad0a77e9463855_MIT6_006S20_r15.pdf#page=4)：全段断行及递推。
- [R stringi stri_wrap](https://bioconductor.case.edu/web/packages/stringi/refman/stringi.html)：平方raggedness的实际算法使用，非完整布局。
- [Knuth line breaking](https://www-cs-faculty.stanford.edu/~knuth/reflections-slides.pdf#page=56)：真实排版复杂度区别。
## V0–V3
V0五组先写失败测试；V1代价模型与DP、固定实验、Python独立真值；V2断行对照及原始数据导出；V3真实Chrome严格改善反例、末行规则、导出、80字符双宽、非法。
复现 node build.cjs; node --test model.test.cjs; node experiment.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测非独评。
