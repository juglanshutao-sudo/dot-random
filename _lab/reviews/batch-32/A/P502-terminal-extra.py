import sys,json
from pathlib import Path
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P502-independent.py'))).load_module()
b=[0]*36;b[0]=b[7]=1;b[35]=-1
assert M.terminal(b)==3
a=M.candidate(M.p,'const M=require("./core.js");console.log(JSON.stringify({forbidden:M.apply(M.initial(),null),simultaneous:M.terminal('+json.dumps(b)+')}))')
assert a==dict(forbidden=None,simultaneous=3)
print('PASS forbidden pass with moves and simultaneous connectivity draw')
