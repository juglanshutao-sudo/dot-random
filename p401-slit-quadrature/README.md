# 单缝衍射求积谱
理想均匀标量平面波，Fraunhofer远场，归一孔径坐标u∈[-.5,.5]，q=(a/λ)sinθ，A=∫ exp(i2πqu)du=sinc(πq)，强度|A|²。中点N点和梯形N+1点半权端点真实逐项复数求和，Kahan累加；解析整数q严格零，极小q<1e−9时sinc与1差低于浮点精度。相邻孔径采样相位差2πq/N；|q|≥N/2处于或超过采样边缘，粗采样可出现伪亮峰。以q=8,N=8为例，理想解析暗纹为0，两离散积分强度近1，不能把伪峰当真实光学。只教学理想标量模型，不作真实设备设计。
固定a/λ=5、20、100，各自物理允许q子集，共160组（相同q是无量纲缩放，非独立物理规律），5种分段数。50位mpmath独立逐点复指数求和与解析sinc验证：解析振幅最大差5.70e−17，离散复数差1.64e−15。保存完整振幅实虚、强度及误差，V0红、V1模型、V2真实数据及独立复算、V3双宽实测。node --test test.cjs；node experiment.cjs；python oracle.py；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。
公开需求：MIT单缝Fraunhofer题 https://web.mit.edu/2.710/Fall06/practice02.pdf#page=1
Stanford Fourier光学单缝sinc积分 https://see.stanford.edu/materials/lsoftaee261/book-fall-07.pdf#page=209
Washington Physics331单缝衍射实验 https://courses.washington.edu/phys331/1d_diffraction/1d_diffraction.php
作者验证。
