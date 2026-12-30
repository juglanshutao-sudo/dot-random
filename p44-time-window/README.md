# P44 昼夜交集
独立 index.html 双击即可使用；指定 UTC 日期（2000–2099）、2–12 位参与者的 IANA 时区与本地可用时段，返回 UTC 0:00–24:00 之内真实共有分钟及最大连续区间。可用为当地每日循环半开区间；结束早于开始跨午夜，起止相同拒绝（歧义），无周末/节日规则。根据最短会议时长标出足够长的区间。不读取日历，也不预约。

## 真实参考与需求
- [IANA Time Zone Theory](https://www.iana.org/time-zones/theory)：地区时区数据包含历史及规则变化。
- [W3C Working with Time and Timezones](https://www.w3.org/TR/timezone/)：公开需求依据；不同地区的时钟及夏令时会改变日期时间语义，选择地区时区而非固定偏移。
- [MDN Intl.DateTimeFormat](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/DateTimeFormat)：浏览器日期格式器可传 IANA 时区。
- [MDN formatToParts](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatToParts)：取得真实当地时/分/日期，输出偏移。

## 实际迭代
V0：按 UTC 分钟判当地循环时段 + 连续段合并，冬季对照首轮测试 evidence/v0-unit.txt。
V1：DST 春跳/秋回、印度半小时偏移、跨午夜、非法数据边界，evidence/v1-unit.txt。
V2：日内条带、共同窗口、时长筛选、当地日期和真实偏移、JSON 导出。
V3：Chromium 操作、秋回示例、修改后结果失效、实际导出与移动端，browser_test.py。
支持 2000–2099 常见分钟级时区转换，依赖浏览器 IANA/ICU 规则版本，不保证未来临时法令，不能替代真实日历；开始/结束显示偏移，遇 DST 变化的跨度不必等于当地钟面差。
复现：node build.cjs；node --test model.test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。
