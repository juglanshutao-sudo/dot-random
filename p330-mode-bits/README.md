# P330 权限位推演纸
纯文本模拟普通三组权限，显式who，有限逗号串的单操作和rwx；不更改用户文件。明确排除特殊位、目录、链接、X、umask、ACL等。不存在权限提升或实际授权保证，课堂演示。
## 需求及核实参照
- [GNU Coreutils mode structure](https://www.gnu.org/s/coreutils/manual/coreutils.pdf#page=255)：普通访问位的三类三位及显示。
- [GNU symbolic modes](https://www.gnu.org/s/coreutils/manual/coreutils.pdf#page=256)：现实权限维护中的符号操作。
- [GNU multiple changes and umask](https://www.gnu.org/s/coreutils/manual/coreutils.pdf#page=259)：逗号顺序和显式who范围。
## V0–V3
V0红测，V1位模型、V2按步可视化、V3真实临时空文件120组chmod/stat与Chromium两宽。node build.cjs; node --test model.test.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
