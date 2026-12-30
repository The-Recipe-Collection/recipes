import re
p = "/work/lasagne.hu.md"
M = dict(x.split("=") for x in """
forro=forró|habvero=habverő|osszes=összes|elokeszitett=előkészített|eddig=eddig|hasznalt=használt
relavans=releváns|hozzavalo=hozzávaló|fazekba=fazékba|rakasa=rakása|fuszerezes=fűszerezés|kostolas=kóstolás
alapjan=alapján|fozes=főzés|oran=órán|keresztul=keresztül|simara=simára|pepesiteni=pépesíteni
marhahus=marhahús|ledaral=ledarál|apro=apró|lyuku=lyukú|olivaolaj=olívaolaj|hevit=hevít|hus=hús|pirit=pirít
parol=párol|hozzaad=hozzáad|fuszerez=fűszerez|szukseg=szükség|eseten=esetén|forroviz=forró víz|potol=pótol
hozzaadas=hozzáadás|utanfuszerezes=utánfűszerezés|olavaszt=olvaszt|aranybarnara=aranybarnára
aprankent=apránként|kevergetes=kevergetés|kozben=közben|kozen=közben|beleont=beleönt|besurit=besűrít
osszeallit=összeállít|vekonyan=vékonyan|felvag=felvág|aljara=aljára|reteg=réteg|teszta=tészta
beletepked=beletépked|sutes=sütés|sutoes=sütés
""".strip().replace("\n", "|").split("|"))
s = open(p, encoding="utf-8").read()
parts = re.split(r"(```mermaid\n.*?\n```)", s, flags=re.S)
assert len(parts) == 3
for i in (0, 2):
	parts[i] = re.sub(r"\w+", lambda m: M.get(m[0], m[0]), parts[i])
open(p, "w", encoding="utf-8").write("".join(parts))
q = "/work/.claude/plans/lasagne-markdown-formatting.md"
t = open(q, encoding="utf-8").read()
old = "\nOut of scope: wording, missing accents, quantities"
assert t.count(old) == 1
t = t.replace(old, "8. Fix the missing Hungarian accents and the misspelled words, outside the Mermaid block.\n\nOut of scope: wording, quantities")
open(q, "w", encoding="utf-8").write(t)
