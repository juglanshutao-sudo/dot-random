# P98 光线会合图
双击 index.html 完全离线，理想薄透镜近轴成像教学。
## 三条真实核实参照/需求
- [OpenStax University Physics 3: Thin Lenses](https://openstax.org/books/university-physics-volume-3/pages/2-4-thin-lenses)：会聚/发散、实像虚像、薄透镜公式及主光线。
- [University of Tennessee: Thin lenses](https://labs.phys.utk.edu/mbreinig/phys222core/modules/m8/thin_lenses.html)：近轴条件、两主光线及在焦点退化。
- [University of Mississippi: Phys224 Lab Thin Lenses](https://www.phy.olemiss.edu/lab/LabPDFs/224/LabManual/11_ThinLenses_224/TAP_ThinLenses_224.pdf)：公开实验要求物距像距关系、焦距符号与横向倍率，教学需求。
## 模型与符号
光从左向右，透镜中心x=0，实物在x=−u，高h>0，焦距f可正负，1/u+1/v=1/f，v=fu/(u−f)，m=−v/u，hi=mh。会聚镜f>0；物距>f实像倒立，u<f虚像正立；发散镜f<0且u>0为缩小正立虚像。u=f严格相等时，无有限像距、像高和倍率，两个出射线平行。光线1平行入射，在x=0,y=h之后斜率−h/f；光线2从原物顶经过光心，x=0,y=0、斜率−h/u。用两条延长出射直线在v位置求交，核对hi。虚像向左延长以虚线绘制，非真实反向光路。近焦时像距可非常大，限制绘图窗口内|v|≤4 max(u,|f|)且|hi|≤20h，否则明确画外，保留精确计算数值。图横纵坐标独立缩放，不可量角。模型仅适用于近轴；以max(h/u,h/|f|)>.2提供教学性提醒，不是实际误差标定。f绝对值1–200cm，u1–1000cm，h.01–20cm。不涉及真实光学器件选型、眼睛防护、激光、像差、孔径或安全。
默认f10/u30/h1：v15，m−.5，像高−.5；物距5则v−10，m2；f−10/u30则v−7.5,m.25。焦点10出射平行。
## V0–V3实做
V0 6条公式、交点、焦点和非法边界测试先失败后实现。V1 比例示意光路及虚像延长线。V2 公式残差、交点校验、像超界提示及近轴警告。V3 实浏览器验证真实/虚像、凹镜、退化、近焦画外、非法f与390px。
node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py；evidence有测试和原始截图。待独立复核。
