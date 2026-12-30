# P220 ISO 周历桥
严格公历YYYY-MM-DD与ISO YYYY-Www-d 双向转换，星期1周一至7周日，周年首周含1月4日，52/53周；基于UTC整日，非地区本地周编号；1900–9998合法年，输出周历/公历超范围拒绝，周起止可跨邻年。日期不正规化滚动，不处理时区/节日/时刻。突出七天与公历周年差。
## 需求与核实参照
- [Python datetime ISO calendar](https://docs.python.org/3/library/datetime.html#datetime.date.isocalendar)：周历与公历转换现实API。
- [Temporal PlainDate](https://tc39.es/proposal-temporal/docs/plaindate.html)：weekOfYear和yearOfWeek应区分。
- [PostgreSQL datetime extract](https://www.postgresql.org/docs/current/functions-datetime.html)：报表中周数与ISO周年并用，防跨年统计混淆。
## V0–V3
V0跨年/53周/闰日等5组测试失败；V1 UTC周一算法、严格校验；V2两方向和反算界面；V3真实离线Chrome跨年、反算、非法周53、闰日及双尺寸。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
