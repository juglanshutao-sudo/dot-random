# 声管模态光谱
一维均匀无损声管，忽略端口修正。端口开为声压节点、闭为粒子位移节点；双开/双闭 f=nc/(2L)，单闭 f=(2n−1)c/(4L)。双闭舍去零频静态模态。左开时 p=sin(kx),u=cos(kx)；左闭时 p=cos(kx),u=−sin(kx)，乘共同时间cos相位，满足线性声压 p∝−∂u/∂x；独立归一化。粒子速度才与粒子位移差90°时间相位。仅可视化，不播放声音。
需求：ETSU 声管在线共振频率实验 https://faculty.etsu.edu/butner/courses/phys2021/Sound_Online_Lab.pdf
Duke 附端口修正讨论与边界推导 https://webhome.phy.duke.edu/~rgb/Class/phy51/phy51/node46.html
Tennessee 课堂管口共振题 https://labs.phys.utk.edu/mbreinig/phys221core/modules/m12/Standing%20sound%20waves.html
V0失败；V1模态与节点；V2瞬态图核对时补充了空间导数和正确时间相位测试，七项全过；V3两宽实际验证。复现 node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
