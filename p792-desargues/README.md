# P792 透视三角轴
需求：射影几何中心透视与轴透视教学。P776 是单个圆锥曲线六边形的对边交点，本题为两个三角形的对应边交点与顶点连线共点关系；也可主动破坏透视。
- https://www.math.uwaterloo.ca/~ljdickey/courses/pmath360/assignments/Note_02_Desargues.pdf#page=1 — 高校 Desargues 双透视定义。
- https://math.utah.edu/~treiberg/Perspect/Perspect.htm — 透视绘图教学与正逆定理。
- https://new.math.uiuc.edu/oldnew/netmath403/dup-publicSP11/affine/desargues.html — 高校交互几何及对偶性。
固定底三角形，有限中心构造 B_i=O+k_i(A_i−O)，平行构造 B_i=A_i+k_i(1,0.45)，可额外横移第三点。齐次叉积求对应顶点连线、交点中心、对应边交点及轴，选叉积范数最大的稳定对；单位齐次点线内积残差<1e−8作为数值透视阈值。|w|<1e−10判无穷远，轴前两分量范数<1e−10判无穷远线。共线三角形/重合边或顶点拒绝；图外有限点列坐标，候选中心/轴在不满足透视时只作数值诊断。固定已知构造场，非数学证明。
V0 无模型实际红测；V1 一般/位似/平行/平移/偏移破坏/退化；V2 1780合法整数透视构造 BigInt精确点线关联及行列式，与浮点结果比较；V3 双尺寸真实浏览器全部预设。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。

V3 视觉复核发现投影点标记传入了含齐次信息的对象而非二维坐标，修正为二维坐标属性 xy 后检查一般预设须显示6顶点+3交点+中心共10标记、SVG不得含NaN，已重新验证双视口。数学核心不变。
