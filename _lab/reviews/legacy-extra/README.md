# P01–P04 补充独立浏览器边界复验

只读检查：复制四个项目入口及源脚本到临时目录后，以 Chromium 158 离线实际操作。未修改项目文件。评审代码绑定（顺序：入口 index.html / model.js / app.js）：

| 项目 | 冻结 blob SHA |
|---|---|
| P01 | 98cad1ad7eb3097ba9c64202004acc30fac62e27 / 118dcb6a8d323ac3f2977306eb2f33f2be115c49 / 4ee3cbf12d39b119e2dd3e5fb4bc49172ad0daee |
| P02 | d428c7255fff43b29cfa56b2c5373c205f915eca / 1e5728641fb8d7ff21f6f6f8994311eba8208625 / cbdb01d197f7509979e6ce5927b2892659b92c7c |
| P03 | 94f650e6b78b52273b4156d118e764e7d81e4386 / cbe825d564a8382a525d29d83b67962b7b3468e4 / 902f6e1d5686659940295a05c0f8a9d1aa466315 |
| P04 | c732287c2ef8741af8d5c271fd1f59effb485c50 / bbe44f63844ff56fdf0d1eae40584d5cec177ca1 / 407566d85ee8ba2f09a95e43ffa1aa5d85787b93 |

**冻结版本 1/11 通过，10 项失败。** 独立案例如下：

| Case | 冻结版实际操作和现象 | 修正后接受条件 |
|---|---|---|
| P01_REJECT_OVERFLOW | E=I=1e−300（有限但不在界面标注范围），点击计算后状态为已计算，CSV 有 NaN/Infinity | 明确拒绝输入，不能显示成功及导出 |
| P01_REJECT_UNDERFLOW | L=1e−300，点击计算后全部挠度退化为 0，CSV 仍开启 | 明确拒绝输入；界面下限应实际执行 |
| P02_CONCENTRIC_UNEQUAL | d=a=100,b=90,c=100, θ=0，两个圆同心但半径不同，错误报告无唯一解、CSV 0/360° 均 coincident | 页面报告不可达，CSV 0/360° 均 unreachable，B 空值 |
| P02_CONCENTRIC_EQUAL | d=a=b=c=100, θ=0；无唯一装配解，CSV两端 coincident | 维持已通过的行为，仍不能随便指定 B |
| P02_DIRTY_STOPS_PLAY_EXPORT | 默认位形播放时将机架长改为 10000（不满足杆长封闭）；输入角继续变化、标记旧残差成功并可导出 | 编辑后停止动画，禁旧导出，显示待应用/无效提示或清空结果 |
| P03_DIRTY_C | 示例已计算，修改 C=0；页面仍显示旧 514.06 h 并可导出 | 禁止旧结果导出，清空或明确标记待重新计算 |
| P03_DIRTY_target | 同上，target=0 | 同上 |
| P03_DIRTY_csv | 同上，改为 `hours,rpm,load_kn\nnot,valid,data` | 同上 |
| P03_REJECT_RATE_OVERFLOW | C=1e−300，点击计算，损伤溢出却显示“理想无穷”；CSV 中 Infinity，损伤比失真 | 拒绝不在输入范围/无法表示的数据，非有限量不得渲染或导出 |
| P04_REJECT_TINY_TIMESTAMPS | 0、1e−310…4e−310 的时间戳与零位移，增益不可表示；状态成功，CSV NaN | 拒绝数值病态/无法表示的时间尺度；禁导出 |
| P04_REJECT_HUGE_POSITIONS | t=0–4s，位置 1e308、−1e308 交替，有限读数但差值/导数超界；CSV NaN/Infinity | 拒绝无法表示的中间量或最终量，不能显示计算完成 |

运行命令（从项目根目录）：

```sh
CHROME_BIN=/path/to/chromium python _lab/reviews/legacy-extra/mechanics_boundary_review.py
```

默认复验现有项目；`--root /path/to/frozen-copy` 可复验冻结输入快照。退出 0 表示上述 11 项皆达到明确接受条件，退出 1 表示存在未达到条件者；[冻结版本实际运行输出](frozen-results.jsonl)。这些边界案例不能代替作者单元测试、定量实验、全量独立终审或实际物理装置验证。
