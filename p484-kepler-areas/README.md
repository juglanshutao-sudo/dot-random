# 椭圆轨道等面积图 P484
离线打开 index.html，仅抽象二维天体课堂模型；没有现实天体的位置、导航、航天设备或任务参数。
- UT Austin [Elliptic orbits](https://farside.ph.utexas.edu/teaching/celestial/Celestialhtml/node33.html) 平/偏/真近点角和周期，真实天体力学教学。
- OpenStax [Laws of Planetary Motion](https://openstax.org/books/astronomy-2e/pages/3-1-the-laws-of-planetary-motion) 等时间等扫面积。
- Princeton [Kepler equation and anomaly exercise](https://kirkmcd.princeton.edu/examples/ph205set6.pdf#page=2) 偏近点角的几何关系和周期。
输入抽象单位 a=.2–5、μ=.1–10、e=0–.9、f=0–1，求 E−e sinE=2πf 用64次单调二分，显式处理 f=0/1；以焦点为原点 x=a(cosE−e), y=b sinE，ν用atan2展开（结束周期为360°）；e=0时参考+ x人为选定，无唯一近日点。A(t)=ab(E−e sinE)/2；每周期八等份扫面积相等，扇形展示用64采样段近似绘制、独立测试用1024段多边形面积核验。T=2π√(a³/μ)，仅数学单位。无摄动、无真实设备、无实际导航或轨道预测。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
