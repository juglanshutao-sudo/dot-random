# 空间节省重频
实际需求：有限存储中快速发现频繁项，UCSB原始SpaceSaving论文和MG均是近似流摘要；与P621纯MG不同。
- https://cs.ucsb.edu/index.php/research/tech-reports/2005-23 SpaceSaving原始研究和需求。
- https://toccata.gitlabpages.inria.fr/toccata/gallery/space_saving.en.html 形式化算法。
- https://www.sciencedirect.com/science/article/pii/0167642382900120 原始Misra–Gries。
仅单位插入，32标签、500次内，容量1–32。同容量不是相同比特数；SS保留上界和登记误差，缺席仅区间，MG计数下界含缺席零；共同严格>N/k的真重频覆盖，SS留存MAE与MG全标签MAE分母不同不能直接排名。漂移为累计流而非近期滑窗。
V0先写频数及区间不变量测试、缺模块红；V1 240组直接频数校验与区间覆盖；V2 144真实合成场景，12种子、4容量、均匀/偏斜/中途漂移、各300项，原始流、标签真值及估计和汇总见evidence/experiment.json（如gzip则先解压并核对SHA）和experiment-summary.txt；V3实际离线双宽、非法/空流、改动清陈旧。实验仅限样本。
复现 node test.cjs; node experiment.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
