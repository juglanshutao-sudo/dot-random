# P41 命名推演台
双击 index.html 即可使用。输入同一目录的文件名（一行一个），按规则顺序处理主名；扩展名保留，首字符点的文件名不视为扩展名。预先发现名单内重名、非法字符、目标被占用与仅大小写变更。规则撤销、JSON 计划导出；无任何文件系统读写或执行命令。大小写比较是简化模型，不能验证真实盘符、文件权限、Unicode 折叠、长度和目录占用，故“无冲突”仅为名单内部结果。

## 实际需求与参考
- [PowerRename](https://learn.microsoft.com/en-us/windows/powertoys/powerrename)：Microsoft 的批量重命名预览/撤销是此工具公开需求证据。这里专注于零权限预演。
- [Win32 文件名约束](https://learn.microsoft.com/en-gb/windows/win32/fileio/naming-a-file)：特殊字符、保留设备名、尾随点/空格限制。
- [Windows/WSL 大小写](https://learn.microsoft.com/en-us/windows/wsl/case-sensitivity)：说明真实目录大小写策略可以不同，工具为近似。

## 实际迭代
V0：model.js 纯规则转换；evidence/v0-unit.txt 是首轮两个测试。
V1：名称校验、索引映射、目标冲突与占用提示；新增边界测试并保留 evidence/v1-unit.txt。
V2：重新排版为规则链 + 预演表，支持导出真实 JSON 与撤销；browser_test.py 执行实际 Chrome 操作。
V3：检查 390px 窄屏、导出内容与无页面错误；保留桌面/手机实拍与 browser-tests.txt。V0/V1 为开发阶段测试，非独立评审。
复现：node build.cjs；node --test model.test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。
