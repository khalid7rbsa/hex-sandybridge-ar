import re
def unescape(s):
    out=[]; i=0
    while i < len(s):
        c=s[i]
        if c!="\\": out.append(c); i+=1; continue
        n=s[i+1] if i+1<len(s) else ""
        if n=="n": out.append("\n"); i+=2
        elif n=="t": out.append("\t"); i+=2
        elif n=='"': out.append('"'); i+=2
        elif n=="\\": out.append("\\"); i+=2
        elif n=="u" and i+2<len(s) and s[i+2]=="{":
            j=s.index("}",i+3); out.append(chr(int(s[i+3:j],16))); i=j+1
        else: out.append(n); i+=2
    return "".join(out)
def lit(s, start):
    i=start; buf=[]; esc=False
    while i<len(s):
        c=s[i]
        if esc: buf.append("\\"+c); esc=False
        elif c=="\\": esc=True
        elif c=='"': break
        else: buf.append(c)
        i+=1
    return unescape("".join(buf)), i
rows=[]
for line in open(r"src\desktop\i18n\arabic.rs",encoding="utf-8"):
    s=line.lstrip()
    if not s.startswith('("'): continue
    en,j=lit(s,2)
    k=s.index(",",j)
    ar,_=lit(s,s.index(chr(34),k)+1)
    rows.append((en,ar))
with open("ar_existing.txt","w",encoding="utf-8") as f:
    for en,ar in rows: f.write(en+"\n    => "+ar+"\n")
print(len(rows))

