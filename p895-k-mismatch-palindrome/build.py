from pathlib import Path
p=Path(__file__).resolve().parent
(p/'index.html').write_text((p/'page.html').read_text().replace('/*CORE*/',(p/'core.js').read_text()).replace('/*UI*/',(p/'ui.js').read_text()))
