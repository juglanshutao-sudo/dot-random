# 三相序分量拆装（P435）
直接打开 index.html，无网络。任意同单位理想复相量 A/B/C 的 Fortescue 数学变换与逆变换，验证分解而非电网安全或继电保护。
- MIT [6.061 readings](https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/pages/readings/) 课程第4章 Introduction to symmetrical components，真实教学需求。
- [SEL Introduction to Symmetrical Components](https://cdn.selinc.com/assets/Literature/Publications/Technical%20Papers/6066_IntroSymmetrical_SZ_20110510_Web.pdf?v=20151130-183025) 相序正负零约定和复数叠加。
- [IEEE Houston educational material](https://r5.ieee.org/houston/wp-content/uploads/sites/32/2016/01/2015-09-29-Basic-Power-System-Comp-Calculations_Rev0.pdf) 从 Fortescue 1918 变换推导；[IEEE 课程活动](https://events.vtools.ieee.org/m/207134) 说明实际学习需要。
输入幅值 0–10000，角度 -360–360°。正序 B 落后 A 120°，负序相反，零序同相。三组共有同一矢量比例（所有输入和分解相量中的最大值）；叠加回去每相残差，数字舍入极小量的角度不定义。零序重合用线宽分层表示。相量单位不得混用；本页不预测真实设备、故障或保护行为。
复现：node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
