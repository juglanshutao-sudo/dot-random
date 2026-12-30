# P298 文件名通行证
限定逐行单组件文本，不读取/修改文件。Windows普通Win32规则：保留字符、控制符、设备名/扩展与末尾点空格，假定最大255 UTF16单元；POSIX UTF8普通单组件：NUL/斜杠、保留目录名与假定255字节。额外独立传统可移植ASCII字符集标签并不保证跨平台成功。不是完整路径或真实FS测试；Unicode无损编码限制明确。
## 需求与核实来源
- [Microsoft Naming Files](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file)：真实Win32限制与跨文件系统差异。
- [Linux pathname(7)](https://man7.org/linux/man-pages/man7/pathname.7.html)：字节、斜杠和NUL、FS-specific限制。
- [POSIX limits.h](https://www.man7.org/linux/man-pages/man0/limits.h.0p.html)：NAME_MAX以字节度量；不能混淆POSIX标准最低保证和常见255。
## 迭代
V0五组红测；V1双规则与编码计量；V2逐行条目、透明限制；V3真实离线Chrome移动与桌面、设备名、长字节和末尾空格。复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
