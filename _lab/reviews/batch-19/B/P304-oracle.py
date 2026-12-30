import random,json,subprocess,ast,operator,math
rng=random.Random(304)
# own grammar generator; Python AST independent precedence, recursive unary operations
def gen(depth):
 if depth<=0 or rng.random()<.3:return str(rng.randrange(1,100)/10)
 if rng.random()<.25:return rng.choice(['+','-','--','+-'])+'('+gen(depth-1)+')'
 return '('+gen(depth-1)+rng.choice(['+','-','*','/'])+gen(depth-1)+')'
def evaluate(e):
 if isinstance(e,ast.Constant):return float(e.value),[float(e.value)]
 if isinstance(e,ast.UnaryOp):
  x,p=evaluate(e.operand);return (+x if isinstance(e.op,ast.UAdd) else -x),p+['u+' if isinstance(e.op,ast.UAdd) else 'u-']
 if isinstance(e,ast.BinOp):
  x,p=evaluate(e.left);y,q=evaluate(e.right);op,fn={ast.Add:('+',operator.add),ast.Sub:('-',operator.sub),ast.Mult:('*',operator.mul),ast.Div:('/',operator.truediv)}[type(e.op)]
  return fn(x,y),p+q+[op]
cases=['1+2*3','-2*-3','--2+.5','-(2+3)/4','2/-2','1/2/3']
for _ in range(160):
 s=gen(4)
 try:v,_=evaluate(ast.parse(s,mode='eval').body)
 except ZeroDivisionError:continue
 if math.isfinite(v):cases.append(s)
expect=[evaluate(ast.parse(s,mode='eval').body) for s in cases]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(M.solve)))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for r,(v,p) in zip(out,expect):assert r['value']==v and r['postfix']==p
bad=['','1+','2(3)','(1','1 2','1**2','1/0','()','1..2','1e3','*3','1+)','sin(2)']
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(s=>{try{M.solve(s);return false}catch{return true}})))"
assert all(json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(bad).encode())))
print('PASS',len(cases),'independent Python AST values/postorder, 13 invalid/zero division')
