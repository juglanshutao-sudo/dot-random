from pathlib import Path
p=Path(__file__).parent
(p/'index.html').write_text((p/'shell.html').read_text().replace('/*CORE*/',(p/'core.js').read_text()).replace('/*TRUTH*/',(p/'truth.js').read_text()).replace('/*UI*/',(p/'ui.js').read_text()))
