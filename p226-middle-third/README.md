# 基底压力三分线
理想矩形单向偏心竖载；刚性基础、压力沿宽线性、沿长均匀、不可受拉。全宽试算 q=P/(BL)(1±6e/B)，中间三分之一无拉应力。越界而在底面内时额外假定三角接触宽3(B/2−|e|)，压力积分与力矩积分以分段线性数值式独立验证。|e|≥B/2无有限正压分布。仅课堂理想力学模型，非真实土体承载、沉降、基础规范或安全建议。
公开需求与核实参照：
- Texas A&M Transportation Institute Cantilever Retaining Wall Design p34，线性压力与中间三分之一静力：https://static.tti.tamu.edu/tti.tamu.edu/documents/236-2F.pdf#page=34
- Michigan Tech workshop 中的教学三角/梯形压力图：https://ctt.web.prod.trans.mtu.edu/sites/default/files/resources/bridge/2023/Bridge_Abutment_Example-workshop_slides.pdf#page=31
- SUSTech repository dissertation p27–28，矩形偏心压力与三角接触宽：https://repository.sustech.edu/bitstream/handle/123456789/21208/Development%20and%20Application....pdf?isAllowed=y&sequence=1#page=28
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。

v0.1.1：中三分线十进制边界按 |6|e|−B|≤4ε max(6|e|,B) 识别机器舍入，边界 qmin 精确为0，中三分线仍全宽；真实越界（例如 B=.6,e=.1000000001）仍部分接触。原红证据与7/7单测、双宽真实回归保留。

v0.1.2：偏心作用线箭头超图域时截在边缘并明确“箭头超图域”，标签独立置于安全横向范围内，避免误示作用线真实位置或裁切文字。新增±20和长小数偏心、最小宽度的真实SVG边界复验（两宽），保留v0.1.1失败记录。
