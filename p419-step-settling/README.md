# 二阶阶跃安定带
抽象标准二阶数学系统，单位直流增益、零初始状态。令τ=ωn t；欠阻尼误差e=e^(−ζτ)[cos(βτ)+ζsin(βτ)/β]、β=√(1−ζ²)。超调exp(−ζπ/β)；峰时π/(ωnβ)。欠阻尼持续安定找到最后严格越界的极值k（绝对误差exp(−ζkπ/β)），在k与k+1间用符号化解析误差二分求第一次入带；之后极值均在闭带内。临界e=e^(−τ)(1+τ)与过阻尼单调误差直接二分；过阻尼采用稳定慢根及expm1公式。ζ=0无安定。band是相对终值半宽，严格越界意味着边界相等仍允许；最终浮点精度有界。仅一般数学教学，不用于实际控制设备。
公开需求：MIT动态系统超调和持续安定定义练习 https://ocw.mit.edu/courses/2-004-dynamics-and-control-ii-spring-2008/8e6878353de8beaeacbab817cb8c314b_lecture_21.pdf#page=3
Michigan CTMS二阶系统分析 https://ctms.engin.umich.edu/CTMS/index.php?example=Introduction&section=SystemAnalysis
Rose-Hulman线性控制课程给定2%安定定义 https://www.rose-hulman.edu/~berry123/Courses/ECE320/ECE320_StudyGuide.pdf#page=62
V0红、V1解析及边界、V2波形带、V3实际双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。

v0.1.1：独评发现规范十进制近极值阈值造成错误分支（ζ=.6/.9，旧失败保留），以及ζ=.9999999999999999近临界峰时精度损失。欠阻尼改为60位固定点BigInt数值计算π、平方根、exp、sin/cos及阈值比较；输入语义为Number.toString规范十进制，不宣称任意字符精度。与极值差小于1e−40时保守标记分类未确定（非形式误差认证）；欠阻尼超调幅值下溢单独标示而非声称严格零。独立100位mpmath针对三例求根核对，结果清单 evidence/v011-independent-math.txt；8项单测与真实双宽回归。早期失败 evidence/v011-red.txt。
