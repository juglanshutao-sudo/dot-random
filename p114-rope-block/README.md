# P114 绳股守恒图
双击 index.html 离线学习固定与动滑轮多股绳约束，纯教学，不用于现实起吊、安全或设备选型。
## 真实参照与需求
- [Oregon State: Mechanical Advantage of Simple Machines](https://boxsand.physics.oregonstate.edu/PH201/Mechanics/Mechanical-Advantage/Content/Mechanical-Advantage-of-Simple-Machines)：公开课堂实验测量负载及施力、位移，承载股数是实际教学需求。
- [UC Santa Barbara: Small Pulleys](https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/20.09.html)：定滑轮1:1，动滑轮1:2、多滑轮1:4等力/位移关系。
- [UW–Madison Physics Museum: Pulleys](https://www.physics.wisc.edu/ingersollmuseum/exhibits/mechanics/pulleys/)：单绳张力和载荷支持股数。
## 模型
三种独立绳路：(1) 定轮，左端直接连接负载，右端向下拉；(2) 绳端固定顶架，经下方一个动轮、上方一个定轮引出自由端；(4) 顶架固定端，经动轮1、定轮1、动轮2、定轮2引出自由端，两动轮同一框架共同运动。轮半径示意相同，绳路连续、垂直支承段和半圆弧。自由体包含载荷和动轮框架（单定轮时只取载荷）。N条直接承载绳段，每段因上升Δh缩短同长度，轮弧不变，自由端新增 Δs，所以 NΔh=Δs。无质量不可伸长绳，理想轮无摩擦/惯量，所有股张力T相等；准静态NT=W（施力T），理想功TΔs=WΔh。方向改变定滑轮本身并不使承载股数增加。图中位移采用25px/m，用统一比例展示变长缩短，绝对初始间距仅示意。
W 0–10000N、自由端位移0–4m。零载荷属于理想极限，代数结果张力0，无法保障实际绳仍绷紧。默认W400N、拉2m，定轮400N/2m，两股200N/1m，四股100N/.5m，功均分别相等（800J、400J、200J），因为相同拉动位移下提升高度不同。假设负载总重量含动轮框架，忽略绳重/摩擦/惯量/伸长/松绳，不适用真实提升安全、部件载荷认证、系绳施工和额定承载。
## 实际V0–V3
V0先写6测试后实现股数与绳长、力及功能量约束，V1绘制三独立连续绳路，V2载荷自由体和数值及残差，V3真实Chromium三构型、位移零和最大、空值失效及390px。node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。evidence含日志与实际截图，待独立复核。
