# 句界缝合实验室 P459 v0.1.0
打开 index.html，即可使用原生句界分段与朴素标点基准。实际编辑器、文本选择、字幕或检索前处理需要划分句子，UAX29 指出句点歧义（缩写/数值/终句），手写正则容易多断或漏断。可自定义人工标注数组对比，但不自动宣称用户标签就是语义真值。
已核实：[ECMA-402 Intl.Segmenter](https://tc39.es/ecma402/#segmenter-objects) API与locale/segment；[Unicode UAX29](https://www.unicode.org/reports/tr29/) 默认句界、句点歧义与本地化；[MDN Intl.Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)；[MDN constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter/Segmenter) sentence granularity。
范围：四预设locale，1–40非空白Unicode片段，合计≤6000 UTF16单元，句界即标注片段累计长度，不计0和末尾；人工选择将段间 ASCII空白放在上一段，含句内缩写、数字、小数、引号、emoji及换行。正则基准明确为连续[.!?。！？…]+与后续ASCII空白[ 空格、Tab、CR、LF]*；保留原文不规范化。Intl 直接运行当前浏览器实现，以返回片段累计原始UTF16长度。TP=命中边界、FP=多切、FN=漏切；precision=TP/(TP+FP)，recall=TP/(TP+FN)，F1=2TP/(2TP+FP+FN)，零分母显示—。不作跨语种总体正确率结论。
V0 写偏移/分母/Unicode/边界单测（缺模型失败），V1实现验证、固定24手标原创案例、两算法与评分模型Node通过；V2用Chromium两宽真实运行每宽24个案例，独立Python逐条复算正则、UTF16边界、分数，测试空分母、非法编辑、emoji、6000单元长文本溢出；V3读取保存24组原始分段和标注，用Python独立重建各locale和micro分数。作者测试不是独立评审。
    143.0.7499.0
    en-US native 7 3 0 P 0.7 R 1.0 F1 0.8235
    ALL native 24 5 2 P 0.8276 R 0.9231 F1 0.8727
    en-US regex 6 5 1 P 0.5455 R 0.8571 F1 0.6667
    ALL regex 22 13 4 P 0.6286 R 0.8462 F1 0.7213
    de-DE native 6 2 0 P 0.75 R 1.0 F1 0.8571
    de-DE regex 5 4 1 P 0.5556 R 0.8333 F1 0.6667
    zh-CN native 6 0 1 P 1.0 R 0.8571 F1 0.9231
    zh-CN regex 6 2 1 P 0.75 R 0.8571 F1 0.8
    ja-JP native 5 0 1 P 1.0 R 0.8333 F1 0.9091
    ja-JP regex 5 2 1 P 0.7143 R 0.8333 F1 0.7692
    Independent corpus labels, regex UTF16, native transcript reconstruction, counts and F1 PASS

实测浏览器版本见 evidence/experiment.json，样本24个是小型构造集，不代表真实语料分布或不同ICU版本。复现：node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。
