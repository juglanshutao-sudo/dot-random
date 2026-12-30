# P171 配置路径核对台
有限INI/TOML键定义审计（100000字符/2000行）。INI无统一规范，本作自定：大小写敏感，ASCII字面节/键名支持点号但不作路径分隔、首个=后的值为原文字面，整行#或;注释、非空行不支持续行，根键允许；重复节仍进入该节并检查重复键。TOML 1.0有限子集：bare/dotted key、单表头、bool/普通十进制int64（无下划线）及有限单行基本/字面字符串（基本字符串仅支持常见短转义，不Unicode转义），#仅引号外注释，拒绝日期/浮点/数组/行内表/带引号键/复杂转义。点号路径区别隐式父表、显式表和点号定义表；同路径重复或标量/表碰撞报错；无效表后不猜测作用域。逐语句只有无冲突才记录。仅定义位置/路径、未解释/导出值、不执行配置、不声称完整TOML/INI；报错后续为近似恢复分析。
## 需求及核实依据
- [TOML 1.0.0](https://toml.io/en/v1.0.0) 点号键定义表、重复表/键约束。
- [Python configparser](https://docs.python.org/3/library/configparser.html) INI实际重复节/键检查与大小写可配置差异。
- [Desktop Entry basic format](https://specifications.freedesktop.org/desktop-entry/latest/basic-format.html) INI风格组内键定义、跨组同名键用途。
## V0–V3
V0先测INI重复与跨节、TOML路径碰撞/隐式父表/不支持；V1有限语法和逐语句路径检查；V2双模式、首次位置与JSON导出；V3真实Chromium样例/无效/导出/1440/320离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
