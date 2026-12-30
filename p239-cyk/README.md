# 语法三角（P239）
双击 index.html。严格CNF：大写单字母变量，S开始，小写单字母终结符；A->a或A->BC，最多128产生式，输入0–24字母；不支持ε（空字符串拒绝）和单位产生式，不自动转换。真实CYK chart长度递增，成员判定而非完整解析树。独立有界左推导广度搜索核验所有1–7位二元字符串254个；无ε时任何推导长度不减少，故边界完整。课程需求/参考：Scranton https://www.scranton.edu/faculty/mccloskey/courses/cmps260/cyk_alg.html；Edinburgh https://opencourse.inf.ed.ac.uk/sites/default/files/2025-01/iads_23_cyk_parsing_2025.pdf；Virginia Tech OpenDSA https://opendsa.cs.vt.edu/ODSA/StandaloneModules/20231208145515/html/CYKParsing.html。
V0 左推导Oracle和边界先红；V1模型；V2真实上三角；V3双宽真实浏览器。node build.cjs；node --test test.cjs；CHROME_BIN 指定浏览器 python browser_test.py。
