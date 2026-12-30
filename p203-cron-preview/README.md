# P203 触发时刻预演台
纯UTC、五字段有限Cron，严格晚于锚点，最多50结果、搜索锚点后2922天（含终点）。日历日期合法性逐日检查，月内日/星期同时受限OR，否则AND。0/7周日；选择范围、列表、数字范围步进；日和星期拒绝 * 的组合和步进（避免各调度器对star flag差异），其余允许通配步进。单数点不支持步进，步进不超过字段范围宽度。不支持名称、命令、宏、L W # ?、DST等，不创建任务，不证明全时域无匹配。
## 需求及核实参照
- [Linux crontab(5)](https://man7.org/linux/man-pages/man5/crontab.5.html)：五字段范围、日与星期受限OR及步进。
- [Google Cloud Scheduler cron](https://docs.cloud.google.com/scheduler/docs/configuring/cron-job-schedules)：真实任务创建时需要预测五字段调度、时区。
- [Kubernetes CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/)：系统周期任务的真实需求；本工具不自动运行。
## V0–V3
V0五组先写测试失败；V1有限解析与按天生成UTC时间；V2输入过期清除和日期OR提示；V3实际离线Chromium闰日、无匹配、步进、非法及1440/320截图。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。
