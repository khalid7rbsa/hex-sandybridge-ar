import io
p="ar_batch04.txt"
lines=open(p,encoding="utf-8").read().splitlines()
out=[]
for l in lines:
    if l.startswith("Sounds →"):
        l="Sounds ||| النغمات"
    elif l.startswith("Hebrew →"):
        l="Hebrew ||| العبرية"
    out.append(l)
open(p,"w",encoding="utf-8",newline="\n").write("\n".join(out)+"\n")
print(len(out))
