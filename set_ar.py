import json,sys
p=sys.argv[1]
with open(p,encoding="utf-8-sig") as f: d=json.load(f)
d["ui_language"]="ar"
with open(p,"w",encoding="utf-8",newline="\n") as f: json.dump(d,f,ensure_ascii=False,indent=2); f.write("\n")
print("ui_language =",d["ui_language"])
