from pathlib import Path
p=Path
p('index.html').write_text(p('shell.html').read_text().replace('/*CORE*/',p('core.js').read_text()).replace('/*UI*/',p('ui.js').read_text().replace('/*PUZZLES*/',p('puzzles.json').read_text())))
