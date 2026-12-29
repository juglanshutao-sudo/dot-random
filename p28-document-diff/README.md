# 改稿对页 · Document Diff / P28
面向修改文稿、讲义、代码说明时想复核两稿差异的读写者。下载双击 index.html 可离线用；粘贴前后文本或实际导入两个UTF-8文本，显示行号、精确行变更、同变更块的词级差。导出 JSON 及可读文本报告。不会修改上传文件、调用外部服务。

## 机制、工作流程及边界
- 两稿各自转 LF（CRLF/CR→LF），末尾换行在分割中保留，空字符串视为零行。保留非换行空白、Tab、重复行与原始字符串大小写，不做语义等价判断。
- 行对齐按最长公共子序列动态规划，平局删除优先；重复行可有多个合法最优对齐，此处只返回确定的一种。新增/删除数的定义是只允许插入/删除的最少行操作（不是替换代价1）。
- 每个连续变更块中按删除、插入各自出现顺序并排，空白行避免和非空白行错配（仅视觉配对），词粒度为 Han/假名字符单个、ASCII字母数字及下划线群、连续空白、其余 Unicode码点单个；以同一精确 LCS 标记词差，词序复杂不等于语义对齐。最多每稿600行与120000 UTF-16单元，单行token>600退回整行展示。
- 可视空白按钮让空格标“·”、Tab 标箭头、空行标∅，只改视觉不改源文字；过滤“仅显示改动”不影响下载完整行操作。JSON ops 中包含类型、精确行值及原新行号，分别滤出非insert/非delete再 join LF，可复原两个归一化版本。
- 输入文件最大500000字节、严格UTF-8解码（无效编码或 NUL 拒绝）；浏览器文本领域规范化换行，不保留原字节编码及 BOM。不直接处理 DOCX/PDF、二进制、Git tree、文件系统补丁或语义化 diff。

## 真需求与三个以上参照（2026-12-30）
- [Git diff 官方文档](https://git-scm.com/docs/git-diff)：存在逐行与词差、空白忽略等实际版本审阅模式；本工具刻意不忽略空白、不实现 Git 命令或提交比较。
- [Python difflib 官方文档](https://docs.python.org/3/library/difflib.html)：文本序列差异与重复序列匹配需求；本作采用完全 LCS，不复制 SequenceMatcher 或其启发式。
- [Unicode UAX29 Text Segmentation](https://unicode.org/reports/tr29/)：多语言文本边界复杂，明确选择有限、可重放的词分割而不宣称符合完整Unicode分词。
- [MDN FileReader](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsText)：本地文本加载为编辑器工作流程的基础。项目使用 File.arrayBuffer + fatal UTF-8 TextDecoder，以避免无效编码默默替换。
- 上述官方工具明确提供差异查看能力，反映真实版本审阅需求；不虚构本工具真实用户评价。

## 设计与阶段
考虑垂直统一补丁、两栏对照、单稿彩色标记、时间线；选择两栏纸本校样兼顾原稿和改稿行号，变更只用两种颜色并辅以文字计数。难点：重复行可重放与空白保真、词层配对不冒充语义解析；最大不确定性是极长文档速度，限规模。
- V0：6个模型测试先红→绿，含CRLF、尾空行、重复行、空格、空字符串/换行差、最短操作及上限。
- V1：双区操作、文件导入、行/词标记、JSON/报告导出。
- V2：作者用实际本地UTF-8文件验证重复行和尾换行与空格回读、非法编码提示；独立终审待安排。
- V3：看校样发现空白删行与非空新增行错配，加入红→绿回归并纠正配对（精确LCS本身未改）；可视空白、仅改动过滤、文本导出每行JSON字符串避免不可见空白记录丢失，真实桌面及390px操作证据。evidence 含 red/green、final-node-tests、browser-test、截图以及真实下载 diff.json/report.txt。当前仅作者自测与冻结，远端及独立评审待执行。

重建 `node build.cjs && node --test`；`CHROME_BIN=/path/to/chromium python browser_test.py`。


## 最终独立验收
本交付快照对应版本 `0.1.0`，入口 SHA-256 `ea9b4cf044d712a56edbd435301d18bbad88359adb69e76823e27465cc625d36`，由 2 位独立评审验证当前版本。前文待审描述为研发阶段记录。
- [独立评审记录](../_lab/reviews/batch-02/root/P28.md)
- [独立评审记录](../_lab/reviews/batch-02/systems/P28.md)
