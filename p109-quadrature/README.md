# 面积收敛仪
打开 index.html；6个解析积分函数、[0,1]、偶数网格2–4096；复合梯形与Simpson同一网格各需n+1个函数值，本实现共享一次采样，两法加权。显示真实差值/误差/倍增阶，图绘制另有采样不计入求积次数。误差≤1e−14时不估阶；参照为解析积分的双精度值，不是任意精度认证。有限光滑 x^(3/2) 是C¹非C²，实测Simpson阶约2.5而非4；折点偶然对齐网格可能误差极小，不能推广。
## 实验
6函数×9偶数网格=54记录，原始采样和值、误差保存 evidence/experiment.json。node experiment.cjs 复现。64→128：x⁴梯形阶1.99997、Simpson4.00000；eˣ约2与4；sin约2和4；x^(3/2)约1.989和2.49973。手算、独立面板求和、光滑收敛及非光滑反例3组单测。
## 参照
- Berkeley Math128A https://persson.berkeley.edu/math128a/lecture_notes/math128a_lecture_notes_chapter_4.html ：复合公式和光滑条件。
- Strang MIT Calculus https://ocw.mit.edu/ans7870/textbooks/Strang/Edited/Calculus_Study_Guide/5.pdf ：不同阶数以及倍增网格。
- Rice Numerical Analysis https://www.cmor-faculty.rice.edu/~caam553/repo/public_html/caam453.pdf ：误差推导及复合求积。
## 迭代
V0测试先写、模型未实现失败；V1积分/误差/固定实验；V2曲线、梯形和表；V3失效清除、机器精度提示、真实双视口操作。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独立评审。
