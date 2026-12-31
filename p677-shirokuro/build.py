from pathlib import Path as P
P('index.html').write_text(P('shell.html').read_text().replace('/*CORE*/',P('core.js').read_text()).replace('/*UI*/',P('ui.js').read_text()).replace('/*LEVELS*/',P('levels.json').read_text()))
