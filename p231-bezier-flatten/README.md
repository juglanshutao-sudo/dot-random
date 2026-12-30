# 弧线折痕实验
10个原创三次Bezier形态（含近拐尖、闭合零弦、共线回折、共点）×3容差(.25,1,3)，每配置2049个独立Bernstein解析点。自适应de Casteljau二分以两内控制点到有限弦线段距离修剪（零弦按点距；回折有限线段投影夹紧），14级熔断并单独计数。固定参数等分使用相同段数；可证伪假设自适应最大误差在容差内，以及同段数低于等分。
误差为真实每点到对应参数区间有限弦段的几何距离，不是同参数线性点差，也不是全折线最近点或双向Hausdorff；参数均匀采样不等弧长；最大采样不是连续最大，而自适应控制点凸包到弦的凸距离上界可证单向界。未讨论拓扑或角度。完整原始点[t,x,y,adaptiveErr,fixedErr]、两折线顶点与统计存 evidence/raw-1..10.json.gz，逐文件解压字节数/SHA256 在 raw-ledger.json。node generate_data.cjs 可复现；CSV为配置摘要。
- [Cambridge FGraphics](https://www.cl.cam.ac.uk/teaching/1718/FGraphics/4.%20Beziers%20Curves%20and%20Surfaces.pdf#page=11) 自适应画线和容差。
- [UW CS559](https://cs559.github.io/559Tutorials/splines/6bez/) de Casteljau 与凸包。
- [Drexel CS430](https://www.cs.drexel.edu/~deb39/Classes/CS430/Lectures/L-08_BezierDrawing.6.pdf#page=4) 分割渲染教学。
V0先红界限/回折边界；V1算法和高密真值；V2双图及同预算实证；V3两宽操作/下载CSV字节校验。node --test test.cjs；node generate_data.cjs；python build.py；CHROME_BIN=... python browser_test.py。离线。

实测61,470点；自适应最大误差 1.2999079648397718，固定最大 2.4355974639781195；自适应较低 7，固定较低 3，其余视作并列（1e−10容差）。
