# 月份输入约束观察台 P844 v0.1.0

按月计费和日期范围需要月份数而非 Unix 时间；P652 date、P700 week 不同，本项是 1970-01 月份零点与整数月 step。

有效格式年月；valueAsNumber 与毫秒无关。step 以月为单位，最小值存在时为步进基准，本夹具无 value attribute，否则零月作为基准。无效年月脚本赋值被规范化为空，非 required；实际用户 input 另测，不替代后端验证。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/month
- https://html.spec.whatwg.org/multipage/input.html#month-state-(type=month)
- https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsNumber

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：月份选择器如何限制 min/max 范围内特定月份与 step](https://stackoverflow.com/questions/75436120/how-to-disable-specific-month-between-min-and-max-of-input-type-month/75436380)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 290 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
独立月份模型 (year-1970)*12+month-1、整数月模差、min/max比较及空值判定；所有组合逐状态验证，两个视口真实 month fill 输入事件分别验证。无效月份被脚本规范化至空值，非必填时有效。
