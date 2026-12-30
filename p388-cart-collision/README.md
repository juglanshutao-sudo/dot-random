# 一维小车碰撞
理想两小车左1右2，右向为正，无外冲量，u1>u2接近才一次碰撞，否则保留速度。动量P=m1u1+m2u2，恢复关系v2−v1=e(u1−u2)，0≤e≤1。v1=(P−m2eΔu)/M，v2=(P+m1eΔu)/M；使用规范Number十进制BigInt构造分子、差与质心动量，再转浮点。能量差=½ reduced_mass·(1−e)(1+e)Δu²，避免近弹性相消。e=0仅瞬时同速；不设定持续粘连。纯课堂质点数学，不描述真实车体撞击性能或安全。
公开需求与参考：Penn State Mechanics Map 一维碰撞、恢复系数 https://mechanicsmap.psu.edu/websites/11_impulse_momentum_particle/11-4_1D_collisions/1D_collisions.html
Rose-Hulman动量碰撞实验及恢复系数 https://www.rose-hulman.edu/Class/phao/PH/JOW/Ph113%20Labs/Physics_lab_manual/chapter_3/impulse/impulse.html
Wisconsin小车碰撞实验动量/能量 https://badger.physics.wisc.edu/lab/manual/node20_ct.html
V0红、V1模型、V2速度示意、V3真实双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
