# P73 书目查重台
面向研究写作、合并手工书目的本地元数据审计。仅粘贴有限、明示 BibTeX 子集：每记录起始 @article{key,（支持 book/inproceedings/misc），每行单一字段，值不嵌套的 {…} 或 "…"，独立 } 结束。注释行以 % 开始。宏/拼接/复杂 BibTeX 拒绝而非猜测。最多2000条，250000字符。只检测 DOI 模式（10.至少4位数字，可带数字子段/非空非空白后缀），不证明注册。支持 doi: 和 DOI resolver URL，URL百分号解码，原始 DOI 不解码、ASCII大小写折叠，不做 Unicode 归一。URL 明文 ?/# 拒绝（可转义）。
同 DOI 三字段非空值不同为冲突；否则缺任一字段为重复待补；否则三字段一致。缺 DOI/不合子集格式分别标记；引用键重复单独提示。并非整条元数据完全相同，不自动删除/合并、不联网；原创数据中 DOI 不保证真实存在。CSV 为审计结果。
## 需求及核实依据
- [DOI Handbook](https://www.doi.org/doi-handbook/DOI_Handbook_Final.pdf#page=45)：ASCII case equivalence 与 Unicode 不归一；据此处理标识符。
- [Crossref Display Guidelines](https://www.crossref.org/display-guidelines/)：推广 https://doi.org 路径，历史 dx 形式仍可用。
- [Crossref conflict report](https://www.production.crossref.org/documentation/reports/conflict-report/)：重复/冲突会影响引用，且同元数据不同 DOI 也需谨慎判断；本工具只做同 DOI 的本地核对。
## V0–V3
V0 测试先行（无模型红灯）；V1 DOI解析、有限BibTeX语法、字段冲突区分；V2 CSV、输入变更失效、合成样例与安全 DOM；V3 真 Chromium 离线、导出、错误输入和390px验证、截图。作者自测，待独立验收。
复现：node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
