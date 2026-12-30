# 三端等效镜像
给定正电阻Y或Δ，求反拓扑；三端任意电位固定，分别以星中心KCL、三角支路电流计算端流入电流。第三端开路测量用直接串并联式求等效，不以同一转换式自证。端对电阻对应AB、BC、CA。仅直流无源理想，非三相电源接线。
公开需求及核实参照：
- Rose-Hulman CLEO ES203 等效电阻作业，转换Δ到Y：https://rose-hulman.edu/groups/AcademicGroups/CLEO/browse/?path=1%2F22%2F253%2F259%2F265%2F19
- UPRM INEL3105 Lecture04 三端对应电阻等效：https://ece.uprm.edu/~gserrano/INEL3105/lectures/lecture04_wye_delta_circuits_ds.pdf#page=5
- Harvey Mudd E84 Circuit Theorems，同端变量保持：https://pages.hmc.edu/ruye/e84/lectures/ch2/node3.html
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
