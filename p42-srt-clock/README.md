# P42 字幕时间尺
打开 index.html；输入或上传 UTF-8 SRT。检测格式、无效区间、序号重复与倒序、重叠。条目图显示前 100 条有效字幕及文件时间范围。偏移为整数毫秒，负值提前，不会自动裁剪，不修改文本/编号或标点；超界拒绝整份导出。上传文件保持 BOM/CRLF；文本框的粘贴/编辑采用浏览器 LF。不会请求网络，原创样例，无音视频。

## 实际需求与真实参照
- [LOC SubRip SRT 格式](https://www.loc.gov/preservation/digital/formats/fdd/fdd000569.shtml)：序号、时间戳、文字分隔。
- [Subtitle Edit 同步帮助](https://www.nikse.dk/subtitleedit/help)：公开需求证据，调整全部时间以提前/延后字幕。
- [Subtitle Edit FAQ](https://github.com/SubtitleEdit/subtitleedit/blob/main/docs/faq.md)：SRT 是通用导出格式，提供同步和校对工具；本作缩小到离线诊断和无损偏移。

## 实际迭代
V0：精确毫秒和块解析，先跑 evidence/v0-unit.txt。
V1：反向切片改写时间行、保留 BOM/CRLF、错误/边界/嵌套重叠测试，evidence/v1-unit.txt。
V2：时间条视图、文本预览、文件输入与真实导出；browser_test.py。
V3：实测并检查移动端、精确导出字节。
范围：严格 HH:MM:SS,mmm 两位小时、箭头前后需空白，空白行分段；不支持非 UTF-8、坐标扩展、正文空行；不判定语义、阅读速度、媒体时长和真实音画同步。重叠仅提示。
复现：node build.cjs；node --test model.test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。

独立初评发现前导零序号 1 与 01 未识别为重复。v0.1.1 改按合法正整数等值检查，新增回归；不改写原序号字符串。
