import sys, io, json, traceback, re

# Globals USER (learner code), TESTS (checker code) and MODE ("run" or "check") are set by the caller.


def _input(prompt=""):
    raise RuntimeError(
        "input() cannot pause the browser runner. Put the value in a variable instead, e.g. name = 'Ada'."
    )


def _exec_src(src, ns):
    buf = io.StringIO()
    old = sys.stdout
    sys.stdout = buf
    try:
        exec(compile(src, "<your code>", "exec"), ns)
    finally:
        sys.stdout = old
    return buf.getvalue()


def _rerun(**over):
    """Run the learner's code again with different starting values, e.g. _rerun(score=95)."""
    src = USER
    for k, v in over.items():
        src, n = re.subn(r"^" + re.escape(k) + r"[ \t]*=.*$", k + " = " + repr(v), src, count=1, flags=re.M)
        if n == 0:
            raise AssertionError(
                "Keep the line `" + k + " = ...` at the top of your code. "
                "The checker changes it to test your code with other values."
            )
    ns = {"__name__": "__main__", "input": _input}
    out = _exec_src(src, ns)
    return ns, out


def _where(e):
    fr = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == "<your code>"]
    return fr[-1].lineno if fr else None


def _main(mode):
    res = {"status": "pass", "msg": "", "line": None, "out": ""}
    ns = {"__name__": "__main__", "input": _input}
    buf = io.StringIO()
    old = sys.stdout
    sys.stdout = buf
    try:
        try:
            exec(compile(USER, "<your code>", "exec"), ns)
        except SyntaxError as e:
            res.update(status="error", msg="SyntaxError: " + str(e.msg), line=e.lineno)
        except BaseException as e:
            res.update(status="error", msg=type(e).__name__ + ": " + str(e), line=_where(e))
    finally:
        sys.stdout = old
    res["out"] = buf.getvalue()
    if mode == "run" or res["status"] != "pass":
        return res
    ns["_out"] = res["out"]
    ns["_src"] = USER
    ns["_rerun"] = _rerun
    try:
        exec(compile(TESTS, "<checks>", "exec"), ns)
    except AssertionError as e:
        res.update(status="fail", msg=str(e) or "A check failed.")
    except BaseException as e:
        res.update(status="fail", msg="While checking, your code raised " + type(e).__name__ + ": " + str(e), line=_where(e))
    return res


json.dumps(_main(MODE))
