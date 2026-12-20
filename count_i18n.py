import re, glob, os
lang_only = {"arabic.rs","turkish.rs","french.rs","russian.rs","portuguese.rs","hungarian.rs","traditional_chinese.rs"}
def keys(path):
    out=[]
    for line in open(path, encoding="utf-8", errors="replace"):
        s=line.lstrip()
        if not s.startswith('("'): continue
        # parse first rust string literal
        i=2; buf=[]; esc=False
        while i < len(s):
            c=s[i]
            if esc: buf.append(c); esc=False
            elif c=="\\": buf.append(c); esc=True
            elif c=='"': break
            else: buf.append(c)
            i+=1
        out.append("".join(buf))
    return out
allk=set(); per={}
for f in glob.glob("*.rs"):
    if f in lang_only: continue
    k=keys(f); per[f]=len(k); allk.update(k)
print("area files entries:", per)
print("unique english keys:", len(allk))
for f in sorted(lang_only):
    k=set(keys(f))
    print(f, "entries:", len(keys(f)), "unique:", len(k), "coverage:", f"{100*len(k&allk)/len(allk):.1f}%")
