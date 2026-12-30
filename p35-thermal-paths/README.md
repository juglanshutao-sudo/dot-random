# 热流双通道 · P35
双击 index.html。以双并联导热路径加两边共享对流热阻的等效网络为练习，换材料导热率/长度/面积率/温差，立即查看节点温度、热流方向、支路热阻、热流份额和与全 A 基线的比较。CSV 可保存全部输入和精确计算值。示意图不是比例截面、不是现实有限元传热。

## 核实的来源与需求
1. [MIT Thermal Resistance Circuits](https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/node118.html)：墙体串并联热阻及并联热流和；用于公开课程的热阻网络分析需求。
2. [MIT OCW 建筑技术课讲义](https://ocw.mit.edu/courses/4-401-introduction-to-building-technology-spring-2006/b30788361b242536dca9acb34f60028c_lec3.pdf#page=4)：复合壁各层和表面对流热阻串联、温降图示；这里只演示抽象网络，不评估建筑性能。
3. [OpenStax Heat, Specific Heat and Heat Transfer](https://openstax.org/books/physics/pages/11-2-heat-specific-heat-and-heat-transfer)：导热、对流机制；此作仅稳态线性导热及定 h 对流，无辐射。
三项来源为公开教学需求，未声称实际用户访谈或现场测量。

## 模型
两个公共等温面之间放置 A、B 线性导热并联路径。A_a=fA、A_b=(1−f)A；G_i=k_iA_i/L_i；G_core=G_A+G_B；R_core=1/G_core；R_L,R_R=1/(hA)。Q=(T_L−T_R)/(R_L+R_core+R_R)；T1=T_L−QR_L，T2=T_R+QR_R；Q_i=Q*G_i/G_core。R_i 在面积为0是开路（null），不是零阻；零温差时份额和基线比为未定义。温度差单位K，温度示值℃，两侧可逆。UI 用面积比例和真实热流比例并列；热流负号保留。
全 A 基线：相同总面积、边界 h、温差，核心全为 A 的 k_A 和 L_A；因此比较只用于同网络假设。面积/长度/导热率/h 均正并限幅，f∈[0,1]；温度−273.15到1500℃用于数值教学，并不意味此范围材料参数恒定可靠。
均质例 hand check：总面积1m²，h_L=h_R=10，k=.1，L=.1，ΔT=12K，R总1.2，Q=10W，两支各5W，T1=29℃、T2=19℃；热桥例 f_A=.9,k_B=1、其他不变，B 仅面积10%，却承担52.632%的热流。为等温界面、零接触热阻且无侧向传热细节的抽象；现实保温、热桥、设备热管理须真实材料、几何、边界与模型验证；不判断安全、湿度/结露、相变或辐射。

## V0–V3
V0：先写5组模型测试，缺模型失败后实现；均质、异质并联、开路、反向和零温差、空非法入参均实测。V1：单页内嵌源代码、独立网图/数据、路径占比可视和CSV。V2：Chromium 实测预设、下载、开路、反向、无温差、空值/失效缓存、390px布局和离线请求；截图实看。V3：全 A 基线与数值残差；温度颜色随温差变化，公开适用边界。
复现：`node build.cjs`；`node --test test.cjs`；`CHROME_BIN=/path/to/chromium python browser_test.py`。evidence 中实际运行结果与桌面/手机截图，独立评审待做。
