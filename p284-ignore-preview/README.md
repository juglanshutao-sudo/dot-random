# P284 忽略规则预演台
有限根.gitignore单份文本、虚拟未跟踪文件/目录。每级最后规则命中，父目录排除优先于后代否定。支持ASCII字母数字._-内部空格、注释#、!、根锚定或含/根定向、basename任意层、末尾/只目录、*及?不跨/，动态编程匹配无任意regex执行。明确拒绝**、类、转义、首尾空格、非法路径/点段/.git、嵌套.gitignore、全局规则、已跟踪文件。虚拟路径最多100、段30且每段≤200；规则100行/200字符。页面纯离线不实际运行Git，不操作用户实际仓库。
## 真实oracle与需求
- [Git gitignore](https://git-scm.com/docs/gitignore)：规则格式、目录排除及否定限制。
- [Git check-ignore](https://git-scm.com/docs/git-check-ignore)：实际命令语义，用隔离临时仓库作为oracle。
- [Pro Git recording changes](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository#_ignoring)：团队维护忽略文件实际需求。
## V0–V3
V0先写5组失败测试；V1有限glob及目录前缀判定；V2虚拟规则回溯UI并真实测试临时仓库312个路径；V3实际离线Chrome祖先/恢复、非法及长路径双宽。oracle脚本仅创建临时测试仓库、读取git check-ignore，不更改用户仓库、不提交/推送。
复现 node build.cjs; node --test model.test.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。

oracle的目录路径末尾/仅作输入类型标记，真实仓库创建对应目录后将规范不带/路径交给check-ignore（CLI若直接输入尾斜杠可能形成空段匹配，不是本模拟的语义）。
