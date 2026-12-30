# P282 时间戳归一台
RFC3339限定完整公历日期及时分秒（允许t/z），精度0–9分数秒；显式Z或±hh:mm，偏移语法最大23:59，不代表实际时区；年份0001–9999且归一后四位年。严格日期校验（包括0–99年JS行为），偏移归一UTC并保留小数位，BigInt POSIX纪元纳秒。明确拒绝闰秒60、-00:00未知本地偏移语义、24:00、超过9位、无offset及扩展信息。只输出绝对时刻，不推断本地时区、不是完整RFC3339。
## 需求与核实参照
- [RFC3339](https://www.rfc-editor.org/rfc/rfc3339.html)：Internet timestamp、日期偏移语法和闰秒/未知偏移。
- [RFC9557](https://www.rfc-editor.org/rfc/rfc9557.html)：对Z本地偏移语义更新和扩展信息，本工具不处理额外语义。
- [Temporal.Instant](https://tc39.es/proposal-temporal/docs/instant.html)：实际纳秒纪元及Date精度损失问题。
## V0–V3
V0五组先写失败测试；V1严格字段/纳秒；V2UTC与精确纪元展示；V3真实Chrome跨日、纪元前1ns、非法日期/闰秒/未知偏移及离线双宽。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
