# P89 日历验轨
本地支持子集验证与事件时间线。150000字符/500事件；单一VCALENDAR，VERSION:2.0/PRODID，公历；VEVENT需要UID唯一、DTSTAMP UTC、DTSTART UTC(YYYYMMDDTHHMMSSZ)或 ;VALUE=DATE:YYYYMMDD，DTEND可选但须同型且严格晚于开始。DATE缺结束默认一天，UTC缺结束默认零时长。SUMMARY可转义换行/逗号/分号/反斜杠，DESCRIPTION/LOCATION允许但不展示；支持空行及折行展开的文本形式。仅1000–9998年，无闰秒；不支持重复事件/浮动时间/时区参数/时长/附件/邀请/提醒/其他未列字段。不是完整RFC语法校验器。相同类型且半开区间有正长度交集时报告；全天DATE与UTC不比较。JSON含本地事件与重叠对，无自动保存和外网。
## 需求与资料
- [RFC5545](https://www.rfc-editor.org/rfc/rfc5545.html) 定义ICS交换、UTC/DATE语义、折行和独占DTEND。
- [RFC7986](https://datatracker.ietf.org/doc/html/rfc7986) 扩展属性说明为何本工具明示有限子集，拒绝不支持字段。
- [RFC5546](https://www.rfc-editor.org/rfc/rfc5546.html) 日历调度另有iTIP消息协议；本工具不发送邀请或访问账号。
## V0–V3
V0单测先行；V1日期严格检查和区间重叠；V2离线事件轨与JSON/失效状态；V3真浏览器导出、无效日期、窄屏及离线检查，作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
