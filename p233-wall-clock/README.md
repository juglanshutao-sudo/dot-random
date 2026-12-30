# P233 墙钟时间分岔器
固定7时区（UTC/New_York/Berlin/Tokyo/Kolkata/Lord_Howe/Auckland），2000–2035年份，精确分钟、秒00。以墙钟字段在UTC作锚点，±26h内3121个UTC分钟通过Intl.DateTimeFormat完整格式化字段匹配，返回唯一、0或所有重复候选。指定范围的整数分钟偏移；运行环境tzdb版本未知且可变化，不预言未来更改、不处理其它历史秒级偏移。没有选择/创建实际事件。
## 需求与核实参照
- [IANA time zones](https://www.iana.org/time-zones)：时区数据及政策更新历史。
- [TC39 Temporal timezone ambiguity](https://tc39.es/proposal-temporal/docs/timezone.html)：墙钟不同于绝对时间，空洞和重复业务决策。
- [ECMA402 DateTimeFormat](https://tc39.es/ecma402/#datetimeformat-objects)：浏览器时区格式化接口。
## V0–V3
V0五组先写失败测试；V1候选分钟枚举；V2显式候选和偏移；V3真实Chrome纽约空洞/重复、Lord Howe半小时重复、跨日、UTC、非法及离线双宽。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。

V1首测UTC偏移出现负零；保留 evidence/v1-negative-zero-red.txt，规范化为0并再验。
