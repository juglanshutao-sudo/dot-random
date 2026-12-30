# 边界调色员 P102
双击 index.html。四张原创正交连通区域图。共享整条格边算邻接，角点不算。区域整体染色，冲突斜纹，撤销/擦除。逐k穷举寻找最小颜色数并限制该关色板。第三关K4有6条边，四区域两两相邻，因此确须4色。提示搜索当前部分涂色的完整解，不保证局部推理、不声称唯一。
## 核实参考及需求
- [OpenStax Contemporary Mathematics graph coloring](https://openstax.org/books/contemporary-mathematics/pages/12-4-navigating-graphs)：地图到图、四色问题背景。
- [Texas A&M Map Coloring](https://see-math.math.tamu.edu/SEE-ProgDescAct/articles/MapColoring/MapColoring.html)：真实教学活动，通常让学生动手涂色。
- [Map solver by kleemans](https://www.kleemans.ch/four-color-theorem-map-solver)：边缘邻接、回溯与最优区别。
## 迭代
V0 连接与邻接、穷举和单测；V1 地图及色板；V2 冲突、死路、提示及撤销；V3 真实浏览器四关完成、冲突、窄屏和离线。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。日志截图 evidence。
