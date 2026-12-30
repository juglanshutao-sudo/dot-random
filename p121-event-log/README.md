# P121 事件追踪尺
纯本地合成JSONL事件关联。每行严格字符串值JSON对象，无重复键或额外字段；ts/id/phase必填，msg可缺，id≤80、msg≤500，不接受空行（末行换行可选）。UTC时间1000–9999年、Z、可选1–3位小数秒；拒绝闰秒、本地偏移及非法日期。1–2000行/200000字符。记录邻近上一行时间倒退、相同时间/ID/phase/msg重复；按ID聚合start/end，缺失或重复均报告且不猜测配对，唯一对且结束不早于开始才输出跨度（零长度允许）；仅log不要求起止。排序保留原始行号，时刻以ms精度，无因果或系统诊断暗示，不上传。
## 需求及参照
- [JSON Lines](https://jsonlines.org/) 逐行数据交换约定。
- [RFC3339](https://www.rfc-editor.org/rfc/rfc3339.html) UTC时间戳日期、秒、小数；这里更严格限定Z与毫秒。
- [OpenTelemetry Logs Data Model](https://opentelemetry.io/docs/specs/otel/logs/data-model/) timestamp、TraceId/SpanId关联需要；这里只为教学使用自定简化schema。
## V0–V3
V0 先测乱序、重复、缺失/反序、UTC和字符串JSON；V1严格解析和唯一配对；V2时间轴、警告与导出；V3真实Chromium交互/导出/错误/手机离线，作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
