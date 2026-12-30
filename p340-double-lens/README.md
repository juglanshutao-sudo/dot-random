# 双透镜光线矩阵
近轴空气薄镜，列向量(y,θ)，L(f)=[1,0;−1/f,1]，P(d)=[1,d;0,1]；M=L₂P(d)L₁。A=1−d/f₁,B=d,C=(d−f₁−f₂)/(f₁f₂),D=1−d/f₂。光从左向右，物点在第一镜左方距离s>0，像距从第二镜正向算：后焦距−A/C；有限物像像距−(As+B)/(Cs+D)，放大率1/(Cs+D)。C=0是无焦系统；Cs+D=0为有限物点出射平行，无有限像。二次透镜允许负焦距。精确十进制分子（规范Number.toString值）判定零而非宽松阈值，求比值仍浮点。单纯理论近轴光学，不实际设备设计。图的横纵独立线性缩放，局部域外焦点/虚像不画，数值仍显示。
公开需求及来源：UC Davis Physics108 薄透镜ABCD考题 https://zhu.physics.ucdavis.edu/Physics108_2010/Physics108_2010_Final.pdf#page=1
Boston University两透镜ABCD练习 https://sites.bu.edu/biomicroscopy/files/2020/07/problem-set-2nd-ed.pdf#page=3
Tennessee双透镜折射系统与平行光焦点 https://labs.phys.utk.edu/mbreinig/phys421/modules/m3/Refracting%20systems.html
V0红、V1七项模型测试（十进制精确无焦及相邻非零）、V2局部光束、V3真双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
