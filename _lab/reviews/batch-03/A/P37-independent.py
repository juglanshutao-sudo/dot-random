# Independent row-mask search: full prefix check on generated column language.
import json,itertools,sys,subprocess
from pathlib import Path
p=Path(sys.argv[1])
puzzles=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify(require(process.argv[1]).puzzles))',str(p/'core.js')],text=True))
def clue(s):
    return tuple(len(x) for x in ''.join(map(str,s)).split('0') if x)
for item in puzzles:
    target=item['bits']; n=len(target)
    r=[clue(row) for row in target]; c=[clue(col) for col in zip(*target)]
    # All binary rows/columns; explicit prefix sets independent of model solve().
    candidates=list(itertools.product((0,1),repeat=n))
    opts=[[a for a in candidates if clue(a)==r[i]] for i in range(n)]
    prefix=[[{a[:k] for a in candidates if clue(a)==c[j]} for k in range(n+1)] for j in range(n)]
    solutions=[]
    def walk(rows):
        k=len(rows)
        if k==n:
            solutions.append(rows[:]); return
        for row in opts[k]:
            new=rows+[row]
            if all(tuple(a[j] for a in new) in prefix[j][k+1] for j in range(n)):
                walk(new)
    walk([])
    assert len(solutions)==1, (item['title'], len(solutions))
    assert [''.join(map(str,row)) for row in solutions[0]]==target
    print(item['title'], 'size',n,'unique',len(solutions),'line clues independently matched')
