# 晶格游走扩散统计
从0开始的一维无偏独立±1步随机游走，端点X=2k−N，k~Bin(N,.5)，方差N。Mulberry32固定种子，每一步实际随机判定，存全格点频数。二项从2⁻ᴺ递推；高斯N(0,N)质量为每个正确奇偶格点区间[x−1,x+1]真实积分，图外单列双尾部，未重新归一化。TV为全格点加图外差的一半。正态积分用8点Gauss-Legendre在半区间分别计算，尾部0.25标准差步积分至40。V1初版单区间8点真实错误7.35e−13、归一化单测失败，原证据保留；V2改两半区间积分并复验。
5种步数×3样本量×3种子45组、实际11,355,300随机步。Python独立逐步PRNG重放所有45频数完全匹配，math.comb精确系数误差1.39e−17、erf/erfc积分质量误差1.11e−16。保存每组真实频数、概率、TV及均值方差；样本越多通常减小抽样误差，但不保证任何固定种子单调。高斯近似是离散格距修正的质量近似，不用于推断真实扩散材料。
公开需求：Harvey Mudd随机游走与二项课堂模拟 https://saeta.physics.hmc.edu/p064/ST-Stochastic.html
Washington University无偏随机游走与高斯近似 https://dasher.wustl.edu/chem478/lectures/lecture-23.pdf#page=3
Florida生物物理随机游走扩散与多次模拟 https://cmp.phys.ufl.edu/PHZ4710/files/unit1/random-walk.html
复现 node experiment.cjs；python oracle.py；node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。V0红、V1模型、V2真实实验及求积修复、V3双宽离线测试。作者验证。
