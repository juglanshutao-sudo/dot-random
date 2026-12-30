# 三栅应变反解台（P434）
直接打开 index.html；离线合成数据课堂反演。
- NI [三栅应变测量及其真实 PCB 测量需求](https://www.ni.com/en/shop/data-acquisition-and-control/strain-and-load/identify-and-characterize-damaging-pcb-assembly-and-test-processes-using-strain-gage-testing.html)，说明仅两栅不能反解剪应变。
- MIT [Transformation of Stresses and Strains](https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/0d670d6da74323e2d82562b0c1289635_MIT3_11F99_trans.pdf) 明确工程剪应变是张量剪应变两倍。
- Micro-Measurements [三栅用途、厂家说明](https://micro-measurements.com/de/node/43) 记录三栅可求方向、剪应变并在已知材料条件下求应力。
- MIT [Unified Engineering biaxial stress and strain](https://ocw.mit.edu/courses/16-01-unified-engineering-i-ii-iii-iv-fall-2005-spring-2006/02ba48770baeafa2478e4d212be75d0d_zm17_20.pdf) 给出平面应力弹性常数关系。
矩形：x=A，y=C，γ=2B−A−C；等角：x=A，y=[2(B+C)−A]/3，γ=2(B−C)/√3；主轴角由 atan2 给出，半径 <1e−10 με 视为数值各向同性并省略轴。E GPa 转 MPa 乘 0.001/με。读数 ±10000 με，E 1–400 GPa，ν 0–0.49。假设理想小应变、各向同性线弹性、平面应力，不预测失效、不指导真实设备测试。实际有限栅平均效应、安装误差、非弹性等均未建模。
复现：node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
