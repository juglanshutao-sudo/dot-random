# 文氏RC选频双谱 P516
离线 index.html；仅无源 Wien RC 串并二端网络的复数频率响应，不涉及有源反馈、振荡器搭建或真实设备。与历史P211双T凹口及P339 RC梯形不同，是串联RC和并联RC带通电压分配。
- HMC [Wien bridge](https://pages.hmc.edu/ruye/e84/lectures/ActiveFilters_sub/node3.html) 不等RC峰值频率数学关系。
- Denver [Electronics 16](https://mysite.du.edu/~etuttle/electron/elect16.htm) 仅采用其中无源 RC 网络幅频与相位段落，等RC峰值 gain=1/3 的真实教育例。
- Georgia Tech [Wien network note](https://leachlegacy.ece.gatech.edu/ece4435/sp08/WienBridge.pdf#page=2) 仅采用无源RC路径带通幅值数学，不使用放大器/反馈内容。
输入R1/R2=.1–100 kΩ，C1/C2=1–1000nF，r=.01–100；理想源输入与开路输出。以p=R1/R2,q=C2/C1，归一化H=j ar/(1−r²+j br)，a=1/√(pq),b=(p+1+q)/√(pq)。f0=1/(2π√(R1R2C1C2))，r=1幅值峰且零相位，Hmax=1/(p+1+q)。相对半功率r低=2/(√(b²+4)+b)，r高=1/r低，稳定计算小根。频点超观察区仍数字报告。独立阻抗分压计算核验实虚部。只讨论被动数学网络；不模拟实际元件/源负载、设计、电路搭建、振荡或设备。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
