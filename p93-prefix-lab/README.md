# 前缀折返实验室
离线打开 index.html，编辑文本/模式或生成数据。以 Unicode 码点为单位（不等同JS UTF-16下标或字素），区分大小写，支持所有重叠命中，匹配前缀函数0起。空模式拒绝，空文本允许；文本≤20000码点，模式≤500。比较次数仅字符等于测试，KMP预处理单列；其他操作、空间与墙钟未测。
## 实验
24种子×3分布×2模式长度8/32=144组，文本1000码点。evidence/experiment.json 含原始文本模式、匹配位置、比较数；experiment-summary.txt 是实测汇总。每类48条，随机朴素62660 KMP搜索59826+预处理1135；重复934848 vs95088+1776；偏斜178828 vs79919+1344。150独立种子通过逐位置切片oracle验证两个算法。固定合成数据，不代表所有真实文本。
## 参照
- CMU15-451 https://www.cs.cmu.edu/~15451-s15/LectureNotes/lecture24.pdf ：失败函数与KMP。
- Cornell CS312 https://www.cs.cornell.edu/courses/cs312/2003sp/lectures/lec27.html ：前缀复用与算法成本。
- Hawaii ICS311 https://courses.ics.hawaii.edu/ReviewICS311/morea/230.string-matching/reading-notes.html ：所有出现位置及前缀预处理。
## 迭代
V0测试先写，模型未创建失败；V1实际算法与144组实验；V2字符覆盖、前缀和条形计数；V3输入失效清除与真实双视口操作。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者自测，非独审。
