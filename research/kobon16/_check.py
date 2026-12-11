import io, collections, re
p = r".cluster\kobon-n16-proof\subagent_01.md"
b = open(p, "rb").read()
print("bytes", len(b))
try:
    s = b.decode("utf-8")
    print("utf-8 ok, chars", len(s))
except Exception as e:
    print("decode error", e)
    raise
print("qed count", s.count("\u220e"))
print("section sign count", s.count("\u00a7"))
bad = [c for c in set(s) if ord(c) == 0xfffd]
print("replacement chars:", bad)
i = s.find("\u00a72")
print("context:", repr(s[i-60:i+30]) if i >= 0 else "none")
