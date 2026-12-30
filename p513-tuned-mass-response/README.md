# 双振子吸振频谱 P513
直接打开 index.html；理想主振子受谐波力、附加振子无直接受力的双自由度线性课堂模型。
- Duke [Tuned Mass Dampers](https://people.duke.edu/~hpgavin/StructuralDynamics/TunedMassDamper.pdf) 有阻尼主振子和无阻尼附加振子的反共振。
- Missouri S&T [Dynamic Absorber with Damping](https://web.mst.edu/~stutts/me242/DynamicAbsorber/DynamicAbsorberWDamping.pdf) 两阻尼系统受迫频响模型。
- Iowa State [Mechanical/structural dynamics teaching](https://faculty.sites.iastate.edu/laflamme/files/inline-files/MBDv3_LR.pdf#page=288) 附加质量阻尼器需求及数学模型。
- Penn State [Dynamic Absorber](https://www.acs.psu.edu/drussell/Demos/absorber/DynamicAbsorber.html) 新峰和反共振教学。
ζ1=.02–.2、μ=.02–.2、f=.7–1.3、ζ2=0–.3，频比用户 .4–1.6；数学计算域0–2。归一化 m1=k1=F=1，k2=μf²、c2=2μζ2f、c1=2ζ1；复阻抗第二行除μ做解析求逆，独立 numpy 完整未除μ矩阵 solve 验证全部27×601点及复数探针。固定样本 ζ1=.05，μ=.05,.1,.2；f=.8,1,1.2；ζ2=0,.05,.15；601点覆盖.4–1.6。原始幅值样本、复探针、峰值、对应频率、r=1、残差已保存。峰值是固定网格最大值，比较只限该范围；不宣称全频减振或最佳真实配置。零吸振阻尼时 f=r 反共振完全抑制主振子，但新增峰和附加响应不为零。实际设备/结构、材料、疲劳、控制、优化设计均不涉及。
复现 node build.cjs；node test.cjs；node experiment.cjs；python oracle.py；CHROME_BIN=/path/to/chromium python browser_test.py。
