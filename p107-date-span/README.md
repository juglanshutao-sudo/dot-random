# P107 历日刻度
纯前推格里高利公历（0001–9999）日历计算。日期固定YYYY-MM-DD，闰年4/100/400规则。序号=前面年份总日数+本年累积日；0001-01-01为1及星期一。方向差=end-start序号；排序后半开区间|差|、闭区间|差|+1、开区间max(0,|差|-1)，包括同日/倒序。闭区间闰日独立计数。偏移整数天数后以二分查找年份逐月反解，超范围拒绝。图展示起止月份，若跨月仅画两端月份，不是所有中间月份；不涉及真实历法改革、时区、时刻/秒数、工作日/节假日。
## 现实需求及3核实依据
- [US Naval Observatory Leap Years](https://aa.usno.navy.mil/faq/leap_years) 闰年世纪规则。
- [Python datetime date](https://docs.python.org/3/library/datetime.html) 前推公历及ordinal定义；实际浏览器结果另用Python date算差核验。
- [timeanddate duration FAQ](https://www.timeanddate.com/date/duration-help.html) 是否计入末日决定实际日期计数，明确端点需要。
## V0–V3
V0 先测世纪、闭开同日、序号极值、400年周期；V1 纯整数前推算法/偏移反解；V2 实际月历、端点说明与异常；V3 Chromium真实输入并与Python日期独立核验、错误、手机/离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
