import re
p = "/work/lasagne.hu.md"
s = open(p, encoding="utf-8").read()
new = '''```mermaid
flowchart LR
	sofrito["sofrito<br/>0 | 3 | 3"]
	ragu["ragu<br/>3 | 3 | 6"]
	ragu_vege["ragu, utolsó 0.5h<br/>6 | 0.5 | 6.5"]
	besamel["besamel<br/>6 | 0.5 | 6.5"]
	osszeallitas["összeállítás<br/>6.5 | 0.5 | 7"]
	sutes["sütés<br/>7 | 1-1.25 | 8-8.25"]
	lasagne(["lasagne"])

	sofrito --> ragu
	ragu --> ragu_vege
	ragu --> besamel
	ragu_vege --> osszeallitas
	besamel --> osszeallitas
	osszeallitas --> sutes
	sutes --> lasagne
```'''
s, n = re.subn(r"```dot\n.*?\n```", lambda m: new, s, flags=re.S)
assert n == 1, n
open(p, "w", encoding="utf-8").write(s)
q = "/work/.claude/plans/lasagne-markdown-formatting.md"
t = open(q, encoding="utf-8").read()
assert t.count("\nOut of scope:") == 1
t = t.replace("\nOut of scope:", "7. Convert the PERT chart from `dot` to a Mermaid flowchart, which GitHub renders.\n\nOut of scope:")
open(q, "w", encoding="utf-8").write(t)
