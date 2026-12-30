# 点链数独
4×4全点Kropki变体：每行列宫1–4不重复，白仅差1、黑仅二倍、双标◉同时，空点均不满足。为避免1/2单标歧义采用额外双标而非其他规则制式。由288个完整4×4 Sudoku枚举，固定顺序挑选4个完整点签名唯一原创新关。提示按唯一解填一格，非解释型提示。
- [UK Puzzle公开全点规则](https://www.ukpuzzles.org/file_download.php?fileid=156&md5=1b99b38941bf1161c5c10daf0815166f#page=17)
- [Krazydad公开Kropki题册](https://files.krazydad.com/kropki/sfiles/KD_KROPKI_kropkisudoku_V1_B37_ltr_booklet.pdf#page=1)
- [公开用户需求/双关系影响规则](https://www.sudoku-royale.com/resources/kropki-sudoku-rules)
V0唯一与点型红；V1遍历288盘及验证；V2全点界面与撤销提示；V3双宽四盘实际填写。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
