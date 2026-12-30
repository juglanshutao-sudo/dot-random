# 三相二瓦特表
平衡正弦三相三线、ABC正序、线量RMS，φ为相阻抗角（正滞后）。数学约定 W1=Re(Vab Ia*)=VLIL cos(30°+φ)，W2=Re(Vcb Ic*)=VLIL cos(30°−φ)。P=W1+W2，Q=√3(W2−W1)，S=√3VLIL；独立理论P=S cosφ,Q=S sinφ。规范Number十进制角差转成最近零点正弦，纯无功特殊角精确，修复早期纯无功相消非零残差（保留失败证据）。极近无功或低角度，两表浮点相加/相减可能丢失微弱结果，独立理论结果另显示残差。V=0或I=0时功率为零、功率因数未定义（输入φ只是形式角）。纯数学课堂，不实际测量接线。
公开需求：NJIT三相二瓦特表负读数问题 https://ecelabs.njit.edu/ece494/lab1.php
Charlotte课程二瓦特表平衡负载/负读数 https://webpages.charlotte.edu/sherlock/elet1212/Nilsson%203%20phase%20chapter.pdf#page=33
Louisville三相功率课程 https://engineering.louisville.edu/raise/EE220/L13.html
V0红、V1数学与纯无功修复、V2读数图、V3真双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
