import re,pathlib
root=pathlib.Path(__file__).resolve().parent.parent/'src'
words=[l.split('\t') for l in (root/'hsk-words.tsv').read_text().splitlines()]
m=[]
for f in ('nghia-1-2.txt','nghia-3.txt','nghia-4.txt'):
    for l in (root/f).read_text().splitlines():
        m+=[x.split('=',1) for x in l.split('|') if x]
print(len(words),len(m))
import difflib
a=[w[1] for w in words]; b=[x[0] for x in m]
for op in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if op[0]!='equal': print(op[0],a[op[1]:op[2]],b[op[3]:op[4]])
