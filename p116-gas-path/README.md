# P116 气体四径图
双击 index.html 离线。理想气体准静态四类过程，状态方程和功热符号教学。
## 真实核实参照及需求
- [OpenStax University Physics 2: Work, Heat, and Internal Energy](https://openstax.org/books/university-physics-volume-2/pages/3-2-work-heat-and-internal-energy)：准静态P–V图功面积和内能定义。
- [OpenStax University Physics 2: Thermodynamic Processes](https://openstax.org/books/university-physics-volume-2/pages/3-4-thermodynamic-processes)：公开课程目标明确要求计算过程的功、热与内能变化；各理想过程和练习。
- [OpenStax University Physics 2: Adiabatic Processes](https://openstax.org/books/university-physics-volume-2/pages/3-6-adiabatic-processes-for-an-ideal-gas)：可逆绝热理想气体 PV^γ常数关系。
## 模型与符号
n固定、理想气体P V=n R T，R=8.314462618 J/(mol·K)，γ常数，Cv=R/(γ−1)。P用kPa、V用L，1 kPa·L=1 J。W定义气体对外做功（膨胀正），Q为吸热正，ΔU=Q−W，ΔU=nCv(T2−T1)。等温 T恒定，W=nRT ln(V2/V1)；等压 P恒定，T2=T1 V2/V1，W=P1(V2−V1)；等容 V恒定，直接选择终温，W=0；可逆绝热 TV^(γ−1)恒定，Q=0,W=−ΔU。等容以温度线性路径进度，其余以体积线性进度，不代表真实时间演变。PV面积以零压线作基线，压缩面积在图中同样向下着色，W符号由方向确定。用400个小段梯形求积验证解析功，离散误差并非能量不守恒。绘制PV路径与起终点、当前位置PVT数值；该过程不是热机循环。
默认n1,T1=300K,V1=10L,V2=20L；等温W≈1728.94J，ΔU=0；等压W≈2494.34J，T2=600K；等容选择450K，则W=0,Q=ΔU；绝热膨胀降温、压缩升温。输入n .1–10mol，T1 150–1000K，V1 .5–100L，其余模式V2/V1 .2–5，等容终温50–3000K，γ1.1–1.667。忽略真实气体、热容温变、相变、不可逆耗散、流动、动态传热/受力与压力设备设计安全；极端状态依然只是理想气体数学模型。
## V0–V3实际迭代
V0六测试先失败后实现四类状态与能量，数值积分交叉检验；V1 PV三量状态及滑块；V2 功热内能条形图与残差；V3 真实离线Chromium验证四过程、压缩负功、游标、非法和390px。
node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。真实截图和日志见 evidence。待独立复核。
