# 共轭方向实验
A=Qdiag(λ)Qᵀ，Householder Q=I−2vvᵀ/(vᵀv), v=(1,...,n)，谱线性或低值簇[1,2]与高端点κ；κ范围1–10000，制造真解交替1/−.5，b=A x*。CG共轭方向递推，SD使用真实残差做精确线搜索；每步重新计算真实相对残差用于停止，计矩阵向量乘含真实残差检查（初值1次，每前进步2次）、不含制造矩阵b，不是墙钟性能。零初值/半真解/真解；cap、停滞、非正分母均诚实处理。
真实实验3维数(4,8,16)×3κ(10,100,1000)×2谱×2初值×2法=72条，58收敛（CG36/36、SD22/36），14达500步上限；9756真实状态。n16 κ1000 线性零初值SD500残差2.71e−4、解误差0.11177，CG16步残差2.91e−14；同κ低值簇SD175步/CG13步，说明仅κ不决定收敛。CG在有限精度可能超过n步或停滞，残差不保证解误差同量级。数据gzip无损，gzip -dc evidence/experiment.json.gz > experiment.json；原SHA见 evidence/experiment-json.sha256。
公开需求与核实参照：
- Berkeley STAT243 Numerical Linear Algebra，CG与SD和条件数 https://stat243.berkeley.edu/fall-2024/units/unit10-linalg.html
- UT Austin ALAFF chapter8 learning goals，SPD、CG有限精度与SD预处理 https://www.cs.utexas.edu/~flame/laff/alaff-beta/chapter08-what-you-will-learn.html
- Illinois CS450 Conjugate Gradient parallel tangents as Krylov subspace notebook，SPD实例 https://relate.cs.illinois.edu/course/cs450-f26/file-version/b66b4515bd9e05be270890a25f08698f45388fcc/demos/upload/06-optimization/Conjugate%20Gradient%20Parallel%20Tangents%20as%20Krylov%20Subspace%20Method.html
node test.cjs；node build.cjs；node experiment.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
