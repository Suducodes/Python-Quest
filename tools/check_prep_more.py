# Every ```python block in prep_more must print exactly what its "# output" comments say.
import contextlib, io, re
from prep_more import MORE

n = 0
for lid, text in MORE.items():
    for code in re.findall(r"```python\n(.*?)```", text, re.S):
        want = [m.group(1).strip() for m in re.finditer(r"^\s*print\(.*\)\s+# (.+)$", code, re.M)]
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            exec(code, {})
        got = out.getvalue().strip().split("\n")
        assert got == want, f"{lid}: prints {got}, comments say {want}"
        n += 1
print(n, "walkthrough code blocks verified")
