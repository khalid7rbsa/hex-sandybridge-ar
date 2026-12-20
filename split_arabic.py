from pathlib import Path
p=Path(r"src\desktop\i18n\arabic.rs")
lines=p.read_text(encoding="utf-8").splitlines()
start=next(i for i,l in enumerate(lines) if l.startswith("const TRANSLATIONS"))
entries=[l for l in lines[start+1:] if l.startswith('    ("')]
assert len(entries)==2207, len(entries)
cut=1100
head=lines[:start]
head=[l.replace("TABLE.get_or_init(|| TRANSLATIONS.iter().copied().collect())",
               "TABLE.get_or_init(|| {\n        TRANSLATIONS\n            .iter()\n            .chain(arabic_more::TRANSLATIONS.iter())\n            .copied()\n            .collect()\n    })") for l in head]
p.write_text("\n".join(head+["const TRANSLATIONS: &[(&str, &str)] = &["]+entries[:cut]+["];",""]),encoding="utf-8",newline="\n")
more=Path(r"src\desktop\i18n\arabic_more.rs")
more.write_text("\n".join([
 "//! The rest of the Arabic (ar) interface strings.",
 "",
 "/// The Arabic strings by their English source, after [`super::arabic`]'s.",
 "#[rustfmt::skip]",
 "pub(super) const TRANSLATIONS: &[(&str, &str)] = &[",
]+entries[cut:]+["];",""]),encoding="utf-8",newline="\n")
print("arabic.rs",len(head)+2+cut+1,"arabic_more.rs",len(entries)-cut+6)
