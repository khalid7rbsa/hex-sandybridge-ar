from pathlib import Path
rows=[l.rstrip("\n").split("\t",1) for l in open("en_keys.tsv",encoding="utf-8")]
prio=["strings.rs","settings_rows.rs","shortcuts.rs","labs.rs","onboarding.rs","routing.rs"]
order={m:i for i,m in enumerate(prio)}
rows.sort(key=lambda r:(order.get(r[0],len(prio)), r[0]))
with open("en_keys_prio.tsv","w",encoding="utf-8") as f:
    for m,k in rows: f.write(f"{m}\t{k}\n")
print(len(rows))
