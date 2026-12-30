# P188 文件头部放大镜
本地选择文件后只切片读取前64字节，签名均从偏移0匹配；支持 WAVE/WebP 的 RIFF 体积字段通配，PNG、JPEG、GIF、PDF、ZIP 家族（含EOCD头）、GZIP。未匹配或短头候选保守显示，扩展名仅与候选规则核对；不鉴定真实格式、完整性、安全、恶意文件、来源或内部容器分类。没有上传、执行、网络、实际文件修改、内容预览或全文读取。合成头部仅演示，并非完整文件。
## 需求与核实参照
- [WHATWG MIME Sniffing](https://mimesniff.spec.whatwg.org/)：网页资源扩展/标称类型可能不可靠；参考图像/音视频/归档固定头部模式。
- [W3C PNG](https://www.w3.org/TR/REC-png-961001)：PNG八字节签名与其检测传输问题的用途，完整格式另有数据块。
- [Library of Congress format identification](https://wwws.loc.gov/preservation/digital/formats/fdd/fdd_explanation.shtml)：档案保全中 magic number 仅为多种自动识别标记之一。
## V0–V3
V0 五组字节规则先行；V1 起始签名及短头候选；V2 本地限读、合成样例、清除与异步竞态取消；V3 实Chromium文件选择读64字节、扩展差异、截断、ZIP及移动/桌面离线。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
