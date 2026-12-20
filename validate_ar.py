import glob, json
known=set()
for line in open("en_keys_prio.jsonl",encoding="utf-8"):
    known.add(json.loads(line)[1])
bad=[]
for path in sorted(glob.glob("ar/ar_batch*.txt")):
    for n,line in enumerate(open(path,encoding="utf-8"),1):
        line=line.rstrip("\n")
        if not line.strip(): continue
        parts=line.split(" ||| ")
        if len(parts)!=2 or not parts[1].strip():
            bad.append((path,n,"separator",line[:80])); continue
        if parts[0] not in known:
            bad.append((path,n,"unknown key",parts[0][:80]))
open("ar_validation.txt","w",encoding="utf-8").write("\n".join(repr(b) for b in bad))
print("bad lines:",len(bad))

