# P250 每周重复预演表
UTC有限iCalendar周重复：FREQ=WEEKLY，BYDAY无重复且含DTSTART星期，WKST任意星期；INTERVAL1–52、持续1–1440分钟；COUNT1–100或含终点UNTIL(≤730天)二选一。基本UTC日期严校验2000–2135，禁止溢出，EXDATE最多50，去重，COUNT先填候选后剔除，未匹配EXDATE另列。不支持完整RRULE、时区、全天、RDATE或修改实例。只在用户点击下载时生成ICS单VEVENT，UTC DTSTAMP和随机UID、固定ASCII标题、CRLF及折行；不接触真实日历。
## 需求与参照
- [RFC5545](https://www.rfc-editor.org/rfc/rfc5545.html#section-3.3.10)：RRULE、COUNT/UNTIL、WKST和EXDATE规范。
- [Dateutil rrule](https://dateutil.readthedocs.io/en/stable/rrule.html)：真实公共重复日期库及参数语义。
- [iCalendar recurrence rule](https://icalendar.org/iCalendar-RFC-5545/3-8-5-3-recurrence-rule.html)：DTSTART同步、排除优先和事件持续时间。
## V0–V3
V0五组测试先写失败；V1有限周迭代/EXDATE/导出；V2实际表单与时间区间、禁旧导出；V3真实Chrome COUNT/UNTIL、下载ICS及非法、双宽离线。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。

V1补充事件结束跨到2136的范围测试（先红后绿），保证时间区间完整在支持年份。
