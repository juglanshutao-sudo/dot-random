# P83 Buck 双态课堂
双击 index.html 离线。理想非同步 Buck 连续导通（CCM）与临界（BCM）教学，不算真实DCM，不作实际设备接线或安全选型。
## 三条已核实参照/需求
- [TI: AN-1197 Selecting Inductors for Buck Converters](https://www.ti.com/lit/an/snva038b/snva038b.pdf)：电感基本 V=L di/dt、CCM/临界/断续波形。
- [TI: SLVAFJ5 Buck converter topology](https://www.ti.com/document-viewer/lit/html/SLVAFJ5)：连续导通波形与拓扑参考。
- [TI: PMLK Buck Experiment Book](https://www.ti.com/lit/ug/ssqu007b/ssqu007b.pdf)：公开教学实验要求测量占空比、开关电压与实际/理想差别，故做波形课堂模拟；不复现实物测试。
## 理想模型、限制
开通：v_sw=Vin, vL=Vin−Vo；关断：v_sw=0, vL=−Vo，正向电感电流经续流二极管。稳态伏秒平衡得 Vo=D Vin，ΔI=(Vin−Vo)D/(fL)，Iavg=Vo/R，Imin=Iavg−ΔI/2，Imax=Iavg+ΔI/2，Rcrit=2Vo/ΔI。L单位μH换H，f单位kHz换Hz。R<Rcrit 为CCM、等号BCM。比较使用16ε×max(Iavg,ΔI)的双精度容差防止临界值误分类。若 R>Rcrit，候选Imin为负，不输出实际Vo/电流/开关波形、仅显示标注的CCM候选以说明假设不成立。真实DCM增益与负载有关，未求解。
默认24V,D=.5,L=100μH,f=100kHz,R=12Ω：Vo12V，Iavg1A，ΔI=.6A，Imin=.7A，Imax1.3A，临界R40Ω；R=80Ω候选Imin−.15A，实际DCM未知。ON和OFF节点状态在D位置取右极限，1回到0，电流连续。在固定输出电压近似、理想开关/二极管、理想电感及无损耗的稳态假设下计算。输出电容不作为输入，不计算纹波电压、电器应力、效率、热、器件规格、闭环稳定等。输入范围 Vin1–100 V，D .01–.99，L1–10000μH，f1–1000kHz，R .1–10000Ω。
## V0–V3实做
V0 先写六项公式/波形/临界/边界测试，再实现。V1 交互电路导通态和独立波形。V2 临界与伏秒校验、轻载不套用CCM。V3 输入失效与真实离线浏览器 CCM/BCM/DCM、ON/OFF、空值和390px；截图刷新。
node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。原始日志和截图 evidence。待独立复核。
