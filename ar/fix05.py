p="ar_batch05.txt"
out=[]
for line in open(p,encoding="utf-8").read().splitlines():
    if not line.strip():
        out.append(line); continue
    if " ||| " in line and " → " in line and line.index("→") < line.index("|||"):
        en=line.split(" → ")[0]
        ar=line.rsplit("||| ",1)[1].rstrip('"')
        line=en+" ||| "+ar
    elif " ||| " not in line and " → " in line:
        line=line.replace(" → "," ||| ",1)
    out.append(line)
open(p,"w",encoding="utf-8",newline="\n").write("\n".join(out)+"\n")
print(len(out))
