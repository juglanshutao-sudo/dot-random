
import hashlib,json,sys
from pathlib import Path
r=Path(__file__).parent
root=Path(sys.argv[1])
details={
881:('658 独立波幅传递矩阵，最大 T/R/χ/k实/虚误差1.70e−14/1.29e−14/8.88e−16/2.55e−14/1.59e−14；无损守恒通过。','声学多层带隙论文、COMSOL Sonic Crystal、DOI 文献相关；全文未逐一核验。'),
882:('800 独立切面与160高分辨率中点积分弧长；最大归一化误差5.9822e−8。','Colorado、Caltech、TAMU课程资料相关；全文未逐一核验。'),
885:('独立黑邻居组合与规范化 Hamilton 环穷举。四关唯一解：晨雾黑格[2,10,15]环8；竹影[0,2,4,13,20]环14；潮线[0,2,9,15,24]环14；星环[0,13,17,18]环20。','puzz.link规则、pzprjs及WCPN原始题型作为背景；未使用其题面。'),
887:('100独立 NumPy FFT/直接内积对照：最大误差2.13e−15、1.74e−13、5.68e−14；含周期歧义、常量。','OpenCV官方phaseCorrelate已搜索核对Fourier shift背景；其他注册论文为背景。'),
889:('756独立算术计数器模型案例；原生 marker 尚未实际测试。','CSS Lists Level 3 与 WHATWG Rendering 规范已核对基本规则；MDN开发者背景。'),
891:('独立GSUB/hmtx：fwid46、pwid28映射；ABC 123 从242.688变448 px；全角ＡＢＣ１２３从384变228.352 px；CJK 256不变；control无相关映射且宽度不变。两枚内嵌字体字节 SHA与OTF完全匹配。','CSS Fonts4、Noto CJK、OpenType 特性；SIL OFL 许可保留，衍生字体内部名称已改 WidthLab。'),
892:('15625独立逻辑状态转移，其中取消点击dirty保留unknown而非伪装原生测试；native点击、clone、reset、FormData待测。','WHATWG HTML input/form-control-infrastructure、MDN indeterminate相关。'),
893:('420独立逐位真值与负载比较，含长度4096。此前无效输入污染a/b：冻结版本先计算aa/bb/candidate成功才提交，静态检查确认；browser_test.py 增加失败后导航回归但尚未运行。','Roaring原论文与格式规范、WAH论文是背景；不冒充原始存储格式。'),
894:('5041穷举二元字串及Unicode混合样例，独立完整子序列集合取交后筛出最长结果，全同。','Greenberg三篇原始arXiv核对标题及范围，明确不同序列与嵌入。'),
896:('637随机树及根变换；独立Floyd-Warshall和全子集枚举最大权距离≥3及tie-break。此前无效输入/根选择污染视图：冻结版本成功才提交p/w/z/rootNode，异常恢复z.root及selector；browser_test.py有回归但未运行。','arXiv2604.27424已核对distance-k术语；其余文献树距离和带权打包背景。')
}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for j in map(json.loads,(r/'static.jsonl').read_text().splitlines()):
 n=int(j['path'][1:4]);d=root/j['path'];assert j['sha']==sha(d/'index.html'),n
 method,refs=details[n]
 hashes='\n'.join(f'- {p.name}: {sha(p)}' for p in sorted(d.iterdir()) if p.is_file() and p.suffix in ('.js','.otf','.json') and p.name!='project.json')
 out=f"""# 独立审查 A · P{n} {d.name}

- 模型/静态层：通过
- 最终独立交付验收：阻塞。实际浏览器因 socket Operation not permitted 拒绝，受支持路径亦无法启动；不绕过。桌面/320px 移动离线操作、native DOM、键盘互动、视觉与截图未实测。
- 入口 SHA-256：{j['sha']}
- 源/模型资产 SHA-256：
{hashes}

## 独立行为证据
{method}

## 静态入口证据
独立HTML解析，{j['ids']}个ID、{j['inline_scripts']}个脚本，重复/无效引用和JS语法等问题{len(j['issues'])}项、缺失字面ID {len(j['missing_literal_ids'])}个。静态检查不代表实际浏览器。证据：static.jsonl/py.log/node.log；独立脚本 oracle.py、independent.cjs、static-entry.py。

## 来源和隐私范围
{refs}
仅审查公开项目来源和实现，无用户私人数据。没有实际联网行为测试；版权范围以项目声明/许可为准，非全文版权审核。

## 剩余阻塞
实际浏览器独立复验和截图。入口重建时须重新核验哈希及对应证据。
"""
 (r/f'P{n}.md').write_text(out)

