import glob, os, json
os.chdir(r"src\desktop\i18n")
lang_only = {"arabic.rs","turkish.rs","french.rs","russian.rs","portuguese.rs","hungarian.rs","traditional_chinese.rs"}
def unescape(s):
    out=[]; i=0
    while i < len(s):
        c=s[i]
        if c != "\\": out.append(c); i+=1; continue
        n=s[i+1] if i+1 < len(s) else ""
        if n=="n": out.append("\n"); i+=2
        elif n=="t": out.append("\t"); i+=2
        elif n=="r": out.append("\r"); i+=2
        elif n=='"': out.append('"'); i+=2
        elif n=="\\": out.append("\\"); i+=2
        elif n=="0": out.append("\0"); i+=2
        elif n=="u" and i+2 < len(s) and s[i+2]=="{":
            j=s.index("}",i+3); out.append(chr(int(s[i+3:j],16))); i=j+1
        else: out.append(n); i+=2
    return "".join(out)
def keys(path):
    out=[]
    for line in open(path, encoding="utf-8", errors="replace"):
        s=line.lstrip()
        if not s.startswith('("'): continue
        i=2; buf=[]; esc=False
        while i < len(s):
            c=s[i]
            if esc: buf.append("\\"+c); esc=False
            elif c=="\\": esc=True
            elif c=='"': break
            else: buf.append(c)
            i+=1
        out.append(unescape("".join(buf)))
    return out
seen=set(); rows=[]
for f in sorted(glob.glob("*.rs")):
    if f in lang_only: continue
    for k in keys(f):
        if k in seen: continue
        seen.add(k); rows.append((f,k))
prio=["strings.rs","settings_rows.rs","shortcuts.rs","labs.rs","onboarding.rs","routing.rs"]
order={m:i for i,m in enumerate(prio)}
rows.sort(key=lambda r:(order.get(r[0],len(prio)), r[0]))
with open(r"C:\Users\khali\hexbuild-sandy\en_keys_prio.jsonl","w",encoding="utf-8") as fh:
    for f,k in rows: fh.write(json.dumps([f,k],ensure_ascii=False)+"\n")
print(len(rows))
