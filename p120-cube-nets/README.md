# 折面档案 P120
双击 index.html。通过格邻接逐次生长、8种平面旋转反射规范化枚举35自由六连方。沿共享边传播面坐标基(r,d,n)，相邻90°转动；六面方向一致、六种不同轴法向、5内部折边时通过。得到11可折、24不可折。筛选图册、彩色标签表示面法向、右侧立方体示意正侧三个面，导出可折网SVG，15–40mm整数尺寸，实线剪边，虚线内部折线，打印；无粘贴舌，应用尺寸后下载。不模拟折叠路径中碰撞或材料厚度。
## 核实参考和需求
- [MathWorld Net](https://mathworld.wolfram.com/Net.html)：立方体11种展开图。
- [CMU Math 21110 homework](https://www.math.cmu.edu/~bkell/21110-2010s/homework-2-sol.pdf)：真实课堂检验11网、14外边和5内折边的练习。
- [Demaine et al. Packing Cube Nets](https://andrewwinslow.com/papers/cube-lncs21.pdf)：35自由六连方及11立方体网背景，独立生成，不拿论文图样。
## 迭代
V0 六连方规范化/折面验证与SVG折线单测；V1 图册和筛选；V2 物理毫米SVG、彩色法向及导出；V3 Chromium 35/11/24选择、SVG XML校验5+14线、非法导出禁用、双屏离线。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。
