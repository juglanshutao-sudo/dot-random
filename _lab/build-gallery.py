from pathlib import Path
import json, html
root=Path(__file__).resolve().parent.parent
states=[]
for p in sorted((root/'_lab/batches').glob('*/state.json')):
    st=json.loads(p.read_text(encoding='utf8'))
    if st.get('status')=='independent_review_complete_delivery_snapshot':
        states.append(st)
rows=[row for st in states for row in st['projects']]
assert len({row['id'] for row in rows})==len(rows), 'duplicate project ID'
assert len({row['path'] for row in rows})==len(rows), 'duplicate project path'
nav=''.join(f'<a href="_lab/batches/{st["batch_id"]}/state.json">批次 {st["batch_id"]}</a>' for st in states)
esc=lambda x:html.escape(str(x),quote=True)
groups=['工程与研究','游戏与视觉','实用与创作','算法与系统']
cards=[]
for i,row in enumerate(rows):
    slot=row['id']
    base=root/row['path']
    if not base.is_dir(): raise ValueError('missing project: '+row['path'])
    category=row.get('gallery_category',groups[(i%16)//4])
    title=row['title']
    status=row.get('status','研发中')
    summary=row.get('summary','')
    links=[]
    if base and (base/'index.html').is_file():
        links.append(f'<a class="primary" href="{esc(base.name)}/index.html">打开作品 ↗</a>')
    if base and (base/'README.md').is_file():
        links.append(f'<a href="{esc(base.name)}/README.md">说明与证据</a>')
    thumb=''
    image_path=next((p for p in [base/'evidence'/'desktop.png',base/'evidence'/'desktop.webp',base/'evidence'/'desktop.jpg'] if p.is_file()),None)
    if image_path:
        thumb=f'<img class="thumb" src="{esc(image_path.relative_to(root).as_posix())}" alt="{esc(title)} 实际运行截图" loading="lazy">'
    cards.append(f'<article data-category="{esc(category)}" data-search="{esc(slot+" "+title+" "+summary+" "+category)}"><div class="tag">{esc(slot)} / {esc(category)}</div>{thumb}<h2>{esc(title)}</h2><p>{esc(summary)}</p><p class="state">{esc(status)}</p><div class="links">{"".join(links)}</div></article>')
legacy='<article data-category="历史迁移" data-search="压力回线 压力表 校核 升降程 历史迁移"><div class="tag">ARCHIVE / 历史迁移</div><img class="thumb" src="pressure-loop--7d3e--p01/evidence/desktop.webp" alt="压力回线实际运行截图" loading="lazy"><h2>压力回线 · 压力表校核台</h2><p>同一参考压力的升程、降程误差与配对回线；可导出 CSV。</p><p class="state">原作 v0.1.1 · 11 文件完整校验 · 另计</p><div class="links"><a class="primary" href="pressure-loop--7d3e--p01/index.html">打开作品 ↗</a><a href="pressure-loop--7d3e--p01/README.md">说明与证据</a></div></article>'
options=''.join(f'<option>{esc(x)}</option>' for x in groups+['历史迁移'])
body=''.join(cards)+legacy
out='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dot Random — 自主研发实验室</title>
<style>
:root{--bg:#f1f3ec;--paper:#fffefb;--ink:#1e2b26;--muted:#63746b;--line:#cbd7cf;--green:#0e634a}*{box-sizing:border-box}body{margin:0;background:var(--bg);font:16px/1.55 system-ui,"Microsoft YaHei",sans-serif;color:var(--ink)}main{padding:36px clamp(14px,5vw,54px) 60px;max-width:1450px;margin:auto}header{border-top:5px solid var(--green);padding:16px 0 20px;display:grid;gap:12px}h1{font-size:clamp(44px,9vw,94px);letter-spacing:-.05em;line-height:.94;margin:0;font-weight:850}.eyebrow,.tag{font-size:12px;font-weight:750;letter-spacing:.12em;color:var(--green)}p{margin:0}.intro{color:var(--muted);max-width:680px}.nav{padding:12px 0;display:flex;gap:12px;flex-wrap:wrap}a{color:var(--green);text-underline-offset:4px}.controls{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:16px 0 20px}label{font-size:13px;color:var(--muted)}input,select{font:inherit;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--paper);color:var(--ink)}input{min-width:0;flex:1}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:12px}article{display:flex;flex-direction:column;gap:10px;min-height:205px;background:var(--paper);border:1px solid var(--line);padding:20px;border-radius:10px;box-shadow:0 2px 4px #00000005}.thumb{width:100%;aspect-ratio:16/10;object-fit:contain;background:#edf1ec;border:1px solid var(--line);border-radius:5px}h2{font-size:23px;line-height:1.15;margin:0;overflow-wrap:anywhere}article p{font-size:14px;color:var(--muted)}article .state{font-size:13px;font-weight:650;color:var(--green);margin-top:auto}.links{display:flex;gap:10px;flex-wrap:wrap;align-items:center;font-size:13px}.links a.primary{padding:7px 10px;background:var(--green);color:white;border-radius:6px;text-decoration:none}.links a:focus-visible{outline:3px solid #cb9b25;outline-offset:4px}.hidden{display:none}footer{padding-top:24px;color:var(--muted);font-size:13px}
</style><main><header><div class="eyebrow">FAIRY / DOT NATIVE R&D — CONTINUOUS LAB</div><h1>DOT<br>RANDOM<span style="color:var(--green)">.</span></h1><p class="intro">与 Codex Random、Gemini Random 独立的研发实验室。只统计实际交付；作者测试和独立验收是不同的状态。</p><nav class="nav"><a href="LAB-SPEC.md">研发规范</a>BATCHNAV</nav></header><div class="controls"><label for="group">类别</label><select id="group"><option>全部</option>OPTIONS</select><label for="search">搜索</label><input id="search" placeholder="标题、项目编号、功能"><span id="count" role="status"></span></div><section class="grid" id="cards">BODY</section><footer>COUNT 个已验收新作品，1 个历史迁移作品，研发与评审状态以批次账本为准。</footer></main><script>
const s=document.querySelector('#search'),g=document.querySelector('#group'),n=document.querySelector('#count');function update(){const q=s.value.trim().toLowerCase();let c=0;for(const a of document.querySelectorAll('article')){const show=(g.value==='全部'||a.dataset.category===g.value)&&a.dataset.search.toLowerCase().includes(q);a.classList.toggle('hidden',!show);if(show)c++}n.textContent=c+' 项'}s.addEventListener('input',update);g.addEventListener('change',update);update()
</script></html>'''.replace('OPTIONS',options).replace('BODY',body).replace('BATCHNAV',nav).replace('COUNT',str(len(rows)))
(root/'index.html').write_text(out,encoding='utf8')
