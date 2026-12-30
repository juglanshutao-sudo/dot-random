# 理想气体混合熵
最初隔开的两纯理想气体同温同压，混合无化学反应。不同物种ΔS=−RΣnᵢ ln xᵢ；两同种气体物理不可区分、不产生混合熵。单组分0 ln0极限0；对于小组分，以n ln(1+n_other/n)使用log1p减少舍入（大组分份额可能显示1，实际小贡献仍保留）。ΔH=0,T同且恒温恒压的状态差ΔG=−TΔS。n为mol、S为J/K。R=8.314462618 J/mol/K。纯抽象热力学，无化学操作。
公开需求：Oregon State混合熵及同气体练习 https://paradigms.oregonstate.edu/act/handout/3901
CSU East Bay理想气体混合及ΔG公式 https://chemistry.csueastbay.edu/~pfleming/chem/351/chap07/mixing.htm
UCSD Gibbs悖论与不可区分性 https://courses.physics.ucsd.edu/2024/Fall/physics140a/LECTURES/USMBOOK.pdf#page=116
V0红、V1log1p公式、V2组分占比、V3真实双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
