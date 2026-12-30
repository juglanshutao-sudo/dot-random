# P316 窗口同行实验台
限定合成数据 partition,key,value；组ASCII ID，整数±10^7或NULL，1–200行。SQLite升序NULL FIRST；key,id稳定ROW_NUMBER/ROWS，key-only RANK/DENSE_RANK/RANGE current peer group frame；SUM忽略NULL且全NULL返回NULL。表格允许局部横滑，不执行任意SQL，不读取真实数据。独立作者SQLite语义 oracle 内存表实测。
## 核实需求与参考
- [SQLite Window Functions](https://www.sqlite.org/windowfunctions.html)：真实peer/window frame语义。
- [PostgreSQL Window Functions](https://www.postgresql.org/docs/current/functions-window.html)：窗口排序与累加实际查询用途。
- [SQLite Aggregate Functions](https://www.sqlite.org/lang_aggfunc.html)：SUM空值语义。
## V0–V3
V0红测，V1解析/分区/peer帧模型，V2直观并排表，V3实际SQLite合成数据集独立比对和离线双宽浏览器。node build.cjs; node --test model.test.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
