# 数字拼边
Tetravex式原创四关（2×2两关、3×3两关）。随机种子生成横纵共享边数字0–5，将方砖固定朝向打乱，重复单边数字允许；不旋转、不需要外边数值约束。按行列向前验证全部排列得唯一，另对9!排列完整验定唯一性。编号独立身份；状态可交换、撤销、提示按唯一解放一砖。
- [GNOME使用规则](https://help.gnome.org/gnome-tetravex/usage.html)
- [GNOME项目与提示需求](https://help.gnome.org/gnome-tetravex/)
- [公开边匹配解法与边界](https://puzzuzu.com/articles/vexed-by-tetravex)
V0红；V1生成和解唯一/独立穷举；V2双网格交换；V3真实双宽四关。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
