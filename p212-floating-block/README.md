# 水线与排液
均匀直立矩形块，中心附加质量忽略其排液，静水无外界力，容器等截面且假定横向可容纳。浮力与重力、所需排液、吃水、液位与溢出体积。沉重时不求落底后的压力或液位；中性候选全浸没深度不唯一；候选液深小于吃水时明确超出模型，拒绝画假位置。不判倾覆稳定，更不用于实际船舶或水上安全。
公开需求与核实参照：
- Brooklyn College CUNY Archimedes lab，分浸没比例和浮/沉情形：https://depthome.brooklyn.cuny.edu/physics/lab/phy1/online/Archimedes_principle_online_v2.pdf#page=4
- Michigan State PHY231，浮体密度比、矩形浮体吃水：https://web.pa.msu.edu/courses/2014summer/phy231/lectures/section_1/ch10_2_S1_pre.pdf#page=11
- UCSB lecture demonstration，排液溢出与浮力关系：https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/36.36.html
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
