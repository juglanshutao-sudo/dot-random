# P185 时长规整台
ISO8601有限固定跨度：±PT 整数 H/M、最多9位小数 S，顺序固定，不接受其它语法。零值统一 PT0S；BigInt 纳秒精确；最大100万小时。日历年/月/周/日全部拒绝（即使为0）；固定PT24H不同于按本地日历P1D。没有时区/日期锚点不做日历运算或闰秒处理。
## 需求与核实参照
- [TC39 Temporal Duration](https://tc39.es/proposal-temporal/docs/duration.html)：相对日期与时区决定日历时长比较，DST需锚点。
- [TC39 Temporal balancing](https://tc39.es/proposal-temporal/docs/balancing.html)：固定时间单位的平衡与最大单位选择；真实 API 需求。
- [Java Duration](https://docs.oracle.com/en/java/javase/22/docs/api/java.base/java/time/Duration.html)：时间跨度以秒/纳秒保存、规范化文本；其固定日约定不用于本工具的日历单位。
## V0–V3
V0 先写5组精确/非法/日历/平衡测试，缺失模型失败；V1 BigInt解析规范化；V2 表单及明确日历警告；V3 实浏览器输入示例、边界、离线及双屏截图。
复现 node build.cjs；node --test model.test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。作者自测非独立审查。
