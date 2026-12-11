import io

p = r".cluster\kobon-n16-proof\subagent_01.md"
s = io.open(p, encoding="utf-8").read()
s = s.replace("configuration of Lemma 6, in which", "configuration of @RIG@, in which")
s = s.replace("Lemma 11", "@9@").replace("Lemma 10", "@8@")
s = s.replace("Lemma 9", "@7@").replace("Lemma 8", "@6@")
s = s.replace("Corollary 8.1", "Corollary 6.1")
for a, b in (("@9@", "Lemma 9"), ("@8@", "Lemma 8"), ("@7@", "Lemma 7"), ("@6@", "Lemma 6")):
    s = s.replace(a, b)
s = s.replace("@RIG@", "Lemma 8")
io.open(p, "w", encoding="utf-8").write(s)
print("renumbered")
