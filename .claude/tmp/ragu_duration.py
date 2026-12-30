def patch(path, pairs):
	s = open(path, encoding="utf-8").read()
	for old, new in pairs:
		assert s.count(old) == 1, old
		s = s.replace(old, new)
	open(path, "w", encoding="utf-8").write(s)

patch("/work/.claude/plans/lasagne-markdown-formatting.md", [
	("both finish at 6.5h. Total time is unchanged.\n",
	 "both finish at 6.5h. Total time is unchanged.\n"
	 "10. The ragu takes 3.5-4h, depending on the tasting. Propagate the range through the chart\n"
	 "    (besamel start 6-6.5h, total 8-8.75h) and update the ragu heading.\n"),
])
patch("/work/olasz/lasagne.hu.md", [
	("órájában indul (szaggatott nyíl).",
	 "órájában indul (szaggatott nyíl). A ragu ideje kóstolástól függ."),
	("3 | 3.5 | 6.5", "3 | 3.5-4 | 6.5-7"),
	("6 | 0.5 | 6.5\"", "6-6.5 | 0.5 | 6.5-7\""),
	("6.5 | 0.5 | 7\"", "6.5-7 | 0.5 | 7-7.5\""),
	("7 | 1-1.25 | 8-8.25", "7-7.5 | 1-1.25 | 8-8.75"),
	("ragu kezdete + 3h", "ragu vége - 0.5h"),
	("### ragu, 3.5h", "### ragu, 3.5h-4h"),
])
