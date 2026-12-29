# P18 v0.1.1 独立复验：PASS
新入口 SHA256 `d2497d0cb146fe86fd6a9d74dfbc688d47d8b001ca67859b3846eae92515b846`
模型 SHA256 不变 `2f8e7e309b69ce0d90104cfe6275e446eb8bb0e1d2d1ab5d6b573b2b0ac3964c`。
审核人 games，非作者。保留 P18.md 原缺陷链。

隔离副本 node --test test.cjs 7/7 PASS，node experiment.cjs 75/75 组在保守界内、协方差SD误差全部合格（75万次）；rho1抵消SD=0且100%合格，原结果复现。python browser_test.py Chromium 158 PASS，实际CSV和390px无横溢/pageerror，十进制闭区间已核验。

额外独立真实浏览器复验：
1. 逐一清空 lower、upper、seed；点击 run，错误状态存在、#metrics清空、#export禁用，恢复值后均可重新计算。n是select不可直接填空；通过程序移除选中项并触发 input，点击 run 同样拒绝。
2. 两个0名义、0公差尺寸，lower=upper=seed=0（明确数字0），n=1000；真实导出1000行，gap_mm全部等于0。
3. 独立测试工具最初错误地对 select 使用 fill 以及读取不存在的显式 value attr，修正为移除选中项和 select_option('1000') 后完整测试通过；均非产品缺陷。
原隐式0缺陷已解决。未修改项目源码。
