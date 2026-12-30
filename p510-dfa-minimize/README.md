# 状态折叠表

需求证据：UW Madison CS520 专门讲 DFA 最小化与区分表；Stony Brook 课件讲 partition refinement；Grinnell CSC341 明确要求去不可达、区分并合并。本原创工具给出最小状态机、可达性、逐轮状态类与最短可区分后缀。

核实参考：
- [UW Madison State Minimization, lecture 7](https://pages.cs.wisc.edu/~shuchi/courses/520-S08/handouts/Lec7.pdf)
- [Stony Brook Automata, partition refinement](https://www3.cs.stonybrook.edu/~cram/cse504/Spring16/Lectures/automata.pdf)
- [Grinnell DFA Decision Procedures](https://eikmeier.sites.grinnell.edu/csc-341-fall-2024/wp-content/uploads/2022/02/dfa-decision-procedures.pdf)

打开 index.html；1–12状态，固定字母表0、1，每行两转移，原状态0起，初始和接受列表有效，空接受集允许。先从初始状态 BFS 得可达集。以接受性分组，再按自身类和两个目标类的签名稳定细分。同步可区分表传播最短区分后缀：ε表示一接受一不接受，若某字母后目标对可区分则前置该字母，直到固定点。等价类与区分表必须一致；合并后的编号按各类最小原状态升序。只接受完整 DFA，不处理 NFA 或缺转移。

V0先写测试红；V1真实480组随机 DFA 用独立状态对乘积图 BFS 核对每对区分、最短后缀长度、最小机任两状态区分与原/新语言等价；V2单HTML交互与陈旧清理；V3真实双宽离线浏览器。

V3 首次浏览器断言发现示例实际最小2状态（原0和2同后继、同接受性），而设计目标及测试预期为3。改示例状态2为自环拒绝态以真实展示一次细分，模型不变；复测全部浏览器路径。
