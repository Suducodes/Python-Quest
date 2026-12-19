/* Python Quest: Zero to Hero. Vanilla JS, no build step. Content comes from js/content.js (window.PQ). */
(function () {
  "use strict";

  var WORLDS = PQ.worlds, HARNESS = PQ.harness;
  var LESSONS = [], BY_ID = {};
  WORLDS.forEach(function (w) {
    w.lessons.forEach(function (l, i) { l.world = w; l.idx = i; LESSONS.push(l); BY_ID[l.id] = l; });
  });
  var DAY = 86400000, INTERVALS = [1, 3, 7, 21, 60];
  var MAIN = WORLDS.filter(function (w) { return w.arc !== "prep"; }), PREP = WORLDS.filter(function (w) { return w.arc === "prep"; });
  var RANKS = ["Zero"].concat(MAIN.map(function (w) { return w.rank; }));

  /* ------------------------------------------------------------ state */
  var KEY = "pq-v1", OLD_KEY = "py7-medimg-gym-v1";
  var S = blank();
  function blank() { return { solved: {}, tries: {}, code: {}, rcode: {}, quiz: {}, rev: {}, days: {}, unlocked: {}, unlockAll: false, play: null, last: null, bonus: 0 }; }
  function load() {
    try {
      var raw = localStorage.getItem(KEY);
      if (raw) { var o = JSON.parse(raw); for (var k in S) if (o[k] != null) S[k] = o[k]; return; }
      var old = localStorage.getItem(OLD_KEY);
      if (old) {
        var p = JSON.parse(old), now = Date.now();
        Object.keys(p.solved || {}).forEach(function (id) { if (p.solved[id] && BY_ID[id]) { S.solved[id] = now; S.rev[id] = { box: 0, due: now + DAY }; } });
        S.tries = p.tries || {}; S.code = p.code || {};
        save(true);
      }
    } catch (e) {}
  }
  var saveT = null;
  function save(now) {
    clearTimeout(saveT);
    var f = function () { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };
    if (now) f(); else saveT = setTimeout(f, 250);
  }
  load();

  /* ------------------------------------------------------------ helpers */
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function inl(s) { return esc(s).replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>"); }
  function fmt(s) {
    return (String(s || "").match(/```[\s\S]*?```|(?:(?!\n\n|```)[\s\S])+/g) || []).map(function (b) {
      b = b.replace(/^\n+|\n+$/g, "");
      if (!b) return "";
      if (/^```/.test(b)) return '<pre class="code">' + hl(b.replace(/^```\w*\n?/, "").replace(/\n?```\s*$/, "")) + "</pre>";
      var lines = b.split("\n");
      if (lines.every(function (x) { return /^- /.test(x); })) return "<ul>" + lines.map(function (x) { return "<li>" + inl(x.slice(2)) + "</li>"; }).join("") + "</ul>";
      return "<p>" + inl(b).replace(/\n/g, "<br>") + "</p>";
    }).join("");
  }
  function dots(n) { return "●●●●●".slice(0, n) + "○○○○○".slice(0, 5 - n); }
  function today(t) { var d = t ? new Date(t) : new Date(); return d.getFullYear() + "-" + (d.getMonth() + 1) + "-" + d.getDate(); }
  function lessonXP(l) { return l.level * 10 + (l.boss ? 20 : 0); }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }

  /* ------------------------------------------------------------ progress maths */
  function totalXP() {
    var xp = S.bonus || 0;
    LESSONS.forEach(function (l) { if (S.solved[l.id]) xp += lessonXP(l); if (S.quiz[l.id] && S.quiz[l.id].first) xp += 5; });
    return xp;
  }
  function wstats(w) {
    var n = w.lessons.length, s = w.lessons.filter(function (l) { return S.solved[l.id]; }).length;
    var boss = w.lessons.filter(function (l) { return l.boss; })[0];
    var any = w.lessons.some(function (l) { return S.solved[l.id] || S.tries[l.id] || S.quiz[l.id]; });
    return { n: n, s: s, pct: n ? s / n : 0, cleared: s / n >= 0.8 && (!boss || !!S.solved[boss.id]), any: any };
  }
  function unlocked(w) {
    if (w.arc === "prep" || w.n === 1 || S.unlockAll || S.unlocked[w.n]) return true;
    var prev = WORLDS[WORLDS.indexOf(w) - 1];
    return wstats(prev).cleared || wstats(w).any;
  }
  function rankInfo() {
    var cleared = MAIN.filter(function (w) { return wstats(w).cleared; }).length;
    var nextW = MAIN.filter(function (w) { return !wstats(w).cleared; })[0];
    var p = nextW ? Math.min(1, wstats(nextW).pct / 0.8) : 1;
    return { i: cleared, name: RANKS[cleared], next: RANKS[cleared + 1], nextW: nextW, p: p };
  }
  function streak() {
    var n = 0, t = Date.now();
    if (!S.days[today(t)]) t -= DAY;
    while (S.days[today(t)]) { n++; t -= DAY; }
    return n;
  }
  function dueList() {
    var now = Date.now();
    return Object.keys(S.rev).filter(function (id) { return BY_ID[id] && BY_ID[id].kind === "run" && S.rev[id].due <= now; });
  }
  function continueTarget() {
    if (S.last && BY_ID[S.last] && !S.solved[S.last]) return BY_ID[S.last];
    for (var i = 0; i < WORLDS.length; i++) {
      var w = WORLDS[i]; if (!unlocked(w) || w.arc === "prep") continue;
      for (var j = 0; j < w.lessons.length; j++) if (!S.solved[w.lessons[j].id]) return w.lessons[j];
    }
    return LESSONS[0];
  }
  function wname(w) { return w.label || "World " + w.n; }
  function crumbHome(w) { return w.arc === "prep" ? '<a href="#/prep">Interview prep</a>' : '<a href="#/">Map</a>'; }
  function lessonState(l) { return S.solved[l.id] ? "solved" : (S.tries[l.id] || S.quiz[l.id] ? "tried" : ""); }

  /* ------------------------------------------------------------ syntax highlighter */
  var KW = {}, BI = {};
  "and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield match case".split(" ").forEach(function (k) { KW[k] = 1; });
  "print len range int float str bool list dict set tuple sorted sum min max abs round enumerate zip map filter open input type isinstance issubclass super any all reversed iter next repr ord chr format id object Exception ValueError TypeError KeyError IndexError ZeroDivisionError RuntimeError AssertionError NameError StopIteration".split(" ").forEach(function (k) { BI[k] = 1; });
  var TOK = /(#[^\n]*)|((?:[rRbBuUfF]{1,2})?(?:"""[\s\S]*?(?:"""|$(?![\s\S]))|'''[\s\S]*?(?:'''|$(?![\s\S]))|"(?:\\.|[^"\\\n])*(?:"|$)|'(?:\\.|[^'\\\n])*(?:'|$)))|(\b(?:0[xob][0-9a-fA-F_]+|\d[\d_]*\.?\d*(?:[eE][+-]?\d+)?j?)|\.\d+\b)|([A-Za-z_]\w*)|(\s+)|([\s\S])/gm;
  function hl(src) {
    var out = "", m, prevWord = "";
    TOK.lastIndex = 0;
    while ((m = TOK.exec(src))) {
      var t = m[0], cls = "";
      if (m[1]) cls = "c";
      else if (m[2]) cls = "s";
      else if (m[3]) cls = "n";
      else if (m[4]) {
        if (prevWord === "def" || prevWord === "class") cls = "d";
        else if (KW[t]) cls = "k";
        else if (t === "True" || t === "False" || t === "None" || t === "self") cls = "v";
        else if (BI[t]) cls = "b";
        else if (src.charAt(TOK.lastIndex) === "(") cls = "f";
        prevWord = t;
      } else if (!m[5]) prevWord = "";
      out += cls ? '<span class="tk-' + cls + '">' + esc(t) + "</span>" : esc(t);
    }
    return out;
  }

  /* ------------------------------------------------------------ editor */
  var editors = [];
  function Editor(host, opts) {
    var self = this;
    this.opts = opts || {};
    host.innerHTML = '<div class="ed"><pre class="ed-gut" aria-hidden="true"></pre><div class="ed-scroll"><div class="ed-inner"><pre class="ed-hl" aria-hidden="true"></pre>' +
      '<textarea class="ed-ta" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" aria-label="' + esc(this.opts.label || "Python code editor") + '"></textarea></div></div></div>';
    this.ta = host.querySelector("textarea"); this.hlEl = host.querySelector(".ed-hl"); this.gut = host.querySelector(".ed-gut");
    this.ta.value = this.opts.value || "";
    this.ta.addEventListener("input", function () { self.paint(); if (self.opts.onChange) self.opts.onChange(self.ta.value); });
    this.ta.addEventListener("keydown", function (e) { self.key(e); });
    this.paint();
    editors.push(this);
  }
  Editor.prototype.get = function () { return this.ta.value; };
  Editor.prototype.set = function (v) { this.ta.value = v; this.paint(); if (this.opts.onChange) this.opts.onChange(v); };
  Editor.prototype.paint = function () {
    var v = this.ta.value, n = v.split("\n").length, min = this.opts.minLines || 4;
    this.hlEl.innerHTML = hl(v) + (v === "" || v.slice(-1) === "\n" ? " " : "");
    var rows = Math.max(n, min), g = "";
    for (var i = 1; i <= rows; i++) g += i + "\n";
    this.gut.textContent = g;
    this.hlEl.style.minHeight = (rows * 1.6 * 13.5 + 24) + "px";
  };
  Editor.prototype.insert = function (txt) {
    var ta = this.ta; ta.focus();
    var ok = false;
    try { ok = document.execCommand("insertText", false, txt); } catch (e) {}
    if (!ok) { ta.setRangeText(txt, ta.selectionStart, ta.selectionEnd, "end"); ta.dispatchEvent(new Event("input", { bubbles: true })); }
  };
  Editor.prototype.mapLines = function (fn) {
    var ta = this.ta, v = ta.value, s = ta.selectionStart, e = ta.selectionEnd;
    var ls = v.lastIndexOf("\n", s - 1) + 1, le = v.indexOf("\n", e - (e > s && v[e - 1] === "\n" ? 1 : 0)); if (le < 0) le = v.length;
    var block = v.slice(ls, le), nb = block.split("\n").map(fn).join("\n");
    ta.setSelectionRange(ls, le); this.insert(nb);
    ta.setSelectionRange(ls, ls + nb.length);
  };
  Editor.prototype.key = function (e) {
    var ta = this.ta, v = ta.value, s = ta.selectionStart, en = ta.selectionEnd;
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); if (this.opts.onSubmit) this.opts.onSubmit(); return; }
    if ((e.ctrlKey || e.metaKey) && e.key === "/") {
      e.preventDefault();
      var lines = v.slice(v.lastIndexOf("\n", s - 1) + 1, en).split("\n");
      var allC = lines.every(function (x) { return /^\s*#/.test(x) || !x.trim(); });
      this.mapLines(function (x) { return allC ? x.replace(/^(\s*)# ?/, "$1") : (x.trim() ? x.replace(/^(\s*)/, "$1# ") : x); });
      return;
    }
    if (e.key === "Escape") { ta.blur(); return; }
    if (e.key === "Tab") {
      e.preventDefault();
      if (e.shiftKey) { this.mapLines(function (x) { return x.replace(/^ {1,4}/, ""); }); return; }
      if (v.slice(s, en).indexOf("\n") >= 0) { this.mapLines(function (x) { return "    " + x; }); return; }
      this.insert("    "); return;
    }
    if (e.key === "Enter" && !e.shiftKey && !e.altKey && !e.ctrlKey && !e.metaKey) {
      var before = v.slice(0, s), line = before.slice(before.lastIndexOf("\n") + 1);
      var ind = line.match(/^[ \t]*/)[0];
      if (/:\s*(#.*)?$/.test(line)) ind += "    ";
      else if (/^\s*(return|break|continue|pass|raise)\b/.test(line) && ind.length >= 4) ind = ind.slice(4);
      e.preventDefault(); this.insert("\n" + ind); return;
    }
    if (e.key === "Backspace" && s === en && s > 0) {
      var ln = v.slice(v.lastIndexOf("\n", s - 1) + 1, s);
      if (ln.length && /^ +$/.test(ln)) {
        e.preventDefault();
        var k = ln.length % 4 || 4;
        ta.setSelectionRange(s - k, s); this.insert("");
      }
    }
  };

  /* ------------------------------------------------------------ Python runner (Pyodide in a Web Worker) */
  var PY = { w: null, ready: false, seq: 0, pending: {}, busy: 0 };
  function pyStatus(state, txt) {
    var d = $("pydot"); d.className = "pydot " + state; $("pytxt").textContent = txt;
  }
  function pyStart() {
    var src =
      'importScripts("https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js");\n' +
      "var pyP = loadPyodide();\n" +
      "pyP.then(function(){ postMessage({ready:true}); }, function(e){ postMessage({fatal:String(e)}); });\n" +
      "onmessage = async function(e){ var d = e.data; try { var py = await pyP;" +
      " try { await py.loadPackagesFromImports(d.user + '\\n' + d.tests); } catch (x) {}" +
      ' py.globals.set("USER", d.user); py.globals.set("TESTS", d.tests); py.globals.set("MODE", d.mode);' +
      " var r = await py.runPythonAsync(d.harness); postMessage({id:d.id, result:r}); }" +
      " catch (err) { postMessage({id:d.id, error:String(err)}); } };";
    try { PY.w = new Worker(URL.createObjectURL(new Blob([src], { type: "text/javascript" }))); }
    catch (e) { PY.w = null; pyStatus("", "Python blocked"); return false; }
    pyStatus("loading", "Loading Python…");
    PY.w.onmessage = function (m) {
      var d = m.data;
      if (d.ready) { PY.ready = true; pyStatus("ready", "Python ready"); return; }
      if (d.fatal) { pyFail("Python could not load: " + d.fatal + "\nCheck your internet connection (Python downloads once, about 10 MB)."); return; }
      var p = PY.pending[d.id]; if (!p) return;
      clearTimeout(p.t); delete PY.pending[d.id]; PY.busy--;
      if (!PY.busy) pyStatus("ready", "Python ready");
      if (d.error) p.res({ status: "error", msg: d.error.split("\n").slice(-4).join("\n"), out: "" });
      else { try { p.res(JSON.parse(d.result)); } catch (x) { p.res({ status: "error", msg: String(d.result), out: "" }); } }
    };
    PY.w.onerror = function (e) { pyFail("Python could not load (" + (e.message || "worker error") + "). Check your internet connection."); };
    return true;
  }
  function pyFail(msg) {
    pyStatus("", "Python unavailable");
    for (var k in PY.pending) { clearTimeout(PY.pending[k].t); PY.pending[k].res({ status: "error", msg: msg, out: "" }); }
    PY.pending = {}; PY.busy = 0; if (PY.w) PY.w.terminate(); PY.w = null; PY.ready = false;
  }
  function pyRestart(reason) {
    for (var k in PY.pending) { clearTimeout(PY.pending[k].t); PY.pending[k].res({ status: "error", msg: reason || "Stopped.", out: "" }); }
    PY.pending = {}; PY.busy = 0; if (PY.w) PY.w.terminate(); PY.w = null; PY.ready = false; pyStatus("", "Python idle");
  }
  function pyRun(user, tests, mode, limit) {
    return new Promise(function (res) {
      if (!PY.w && !pyStart()) { res({ status: "error", msg: "This browser blocked the in-page Python runner. Try Chrome, Edge or Firefox.", out: "" }); return; }
      var id = ++PY.seq, wasReady = PY.ready;
      var t = setTimeout(function () {
        delete PY.pending[id];
        pyRestart("Python was restarted.");
        res({ status: "error", out: "", msg: wasReady ? "Stopped after " + (limit || 10000) / 1000 + " seconds. You probably have an infinite loop (a while loop whose condition never becomes False). Python restarted; fix it and run again." : "Python took too long to load. Check your internet connection and try again." });
      }, wasReady ? (limit || 10000) : 120000);
      PY.pending[id] = { res: res, t: t }; PY.busy++;
      if (PY.ready) pyStatus("loading", "Running…");
      PY.w.postMessage({ id: id, user: user, tests: tests || "", mode: mode, harness: HARNESS });
    });
  }
  function tipFor(msg) {
    if (/NameError/.test(msg)) return "Tip: a name is misspelt, or used before it is defined.";
    if (/IndentationError/.test(msg)) return "Tip: check the spaces at the start of the line. Python groups code by indentation.";
    if (/SyntaxError/.test(msg)) return "Tip: look for a missing colon, bracket or quote on (or just before) that line.";
    if (/NoneType|got None|returned None/.test(msg)) return "Tip: something returned None. Did you forget `return`, or is it indented inside a loop?";
    if (/TypeError: unsupported operand|can only concatenate/.test(msg)) return "Tip: you are mixing types, e.g. adding a str and an int. Convert with int() or str().";
    if (/IndexError/.test(msg)) return "Tip: you asked for a position that doesn't exist. Remember indexes start at 0 and end at len - 1.";
    if (/KeyError/.test(msg)) return "Tip: that key isn't in the dict. Use .get(key, default) or check with `in` first.";
    if (/RecursionError/.test(msg)) return "Tip: your recursive function never reaches its base case.";
    if (/Ellipsis/.test(msg)) return "Tip: there is still a `...` placeholder in your code. Replace it with real code.";
    return "";
  }
  function outHTML(r, mode) {
    var where = r.line ? " (line " + r.line + ")" : "";
    var o = r.out ? '<span class="o"><span class="lbl">Printed output</span>' + esc(r.out) + "</span>" : "";
    if (mode === "run") {
      if (r.status === "pass") return '<div class="out"><span class="lbl">Output</span>' + (r.out ? esc(r.out) : '<span class="muted">(nothing printed)</span>') + "</div>";
      return '<div class="out"><span class="lbl">Output</span>' + esc(r.out) + '<span class="err">' + esc(r.msg + where) + "\n" + esc(tipFor(r.msg)) + "</span></div>";
    }
    if (r.status === "pass") return '<div class="out ok">✓ All checks passed!' + o + "</div>";
    var head = r.status === "error" ? "✗ Your code crashed" + where + ":\n" : "✗ Not yet" + where + ":\n", tip = tipFor(r.msg);
    return '<div class="out bad">' + esc(head + r.msg + (tip ? "\n" + tip : "")) + o + "</div>";
  }

  /* ------------------------------------------------------------ feedback: toast, confetti, modal */
  var toastT;
  function toast(html) {
    var t = $("toast"); t.innerHTML = html; t.classList.add("show");
    clearTimeout(toastT); toastT = setTimeout(function () { t.classList.remove("show"); }, 2600);
  }
  function confetti() {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var c = document.createElement("canvas"); c.className = "confetti"; document.body.appendChild(c);
    var W = c.width = innerWidth, H = c.height = innerHeight, ctx = c.getContext("2d");
    var cols = ["#ffd43b", "#4b8bd4", "#3ddc97", "#ff79c6", "#ffb347"], P = [];
    for (var i = 0; i < 140; i++) P.push({ x: W / 2 + (Math.random() - .5) * 200, y: H * 0.65, vx: (Math.random() - .5) * 14, vy: -Math.random() * 15 - 6, r: Math.random() * 6 + 3, c: cols[i % 5], a: Math.random() * 6 });
    var t0 = performance.now();
    (function f(t) {
      var k = (t - t0) / 1600; ctx.clearRect(0, 0, W, H);
      P.forEach(function (p) { p.x += p.vx; p.y += p.vy; p.vy += 0.45; p.a += 0.2; ctx.globalAlpha = Math.max(0, 1 - k); ctx.fillStyle = p.c; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.a); ctx.fillRect(-p.r / 2, -p.r / 4, p.r, p.r / 2); ctx.restore(); });
      if (k < 1) requestAnimationFrame(f); else c.remove();
    })(t0);
  }
  function modal(icon, title, body, btn) {
    var m = document.createElement("div"); m.className = "modal";
    m.innerHTML = '<div class="card" role="dialog" aria-modal="true"><div class="big">' + icon + "</div><h2>" + title + '</h2><p class="muted">' + body + '</p><button class="btn pri">' + (btn || "Keep going") + "</button></div>";
    document.body.appendChild(m);
    var b = m.querySelector("button"); b.focus();
    var close = function () { m.remove(); };
    b.onclick = close; m.onclick = function (e) { if (e.target === m) close(); };
    m.onkeydown = function (e) { if (e.key === "Escape") close(); };
  }

  /* ------------------------------------------------------------ awarding */
  function award(fn) {
    var r0 = rankInfo().i, cl0 = MAIN.map(function (w) { return wstats(w).cleared; });
    var gained = fn();
    if (gained) { S.days[today()] = true; save(); }
    topbar();
    var r1 = rankInfo();
    var newly = MAIN.filter(function (w, i) { return !cl0[i] && wstats(w).cleared; })[0];
    if (r1.i > r0) {
      confetti();
      modal("🏅", "Rank up: <b>" + esc(r1.name) + "</b>", newly ? "You cleared World " + newly.n + ": " + esc(newly.title) + "." + (MAIN[MAIN.indexOf(newly) + 1] ? " The next world is unlocked." : " You finished the whole quest. Legend.") : "Keep going.", "Onward");
    }
    return gained;
  }
  function solve(l, review) {
    return award(function () {
      var now = Date.now();
      if (review) {
        var r = S.rev[l.id] || { box: 0 };
        r.box = Math.min(r.box + 1, INTERVALS.length - 1); r.due = now + INTERVALS[r.box] * DAY; S.rev[l.id] = r;
        S.bonus = (S.bonus || 0) + 5; return 5;
      }
      if (S.solved[l.id]) return 0;
      S.solved[l.id] = now;
      if (l.kind === "run") S.rev[l.id] = { box: 0, due: now + DAY };
      return lessonXP(l);
    });
  }

  /* ------------------------------------------------------------ top bar */
  function topbar() {
    var r = rankInfo();
    $("xp").textContent = totalXP();
    $("streak").textContent = streak();
    $("rankChip").textContent = r.name;
    var due = dueList().length, b = $("dueBadge");
    b.hidden = !due; b.textContent = due;
  }

  /* ------------------------------------------------------------ views */
  var view = $("view");
  function setNav(k) { document.querySelectorAll("#nav a").forEach(function (a) { a.classList.toggle("on", a.dataset.nav === k); }); }

  function mapView() {
    setNav("map");
    var r = rankInfo(), cont = continueTarget(), solvedN = LESSONS.filter(function (l) { return S.solved[l.id]; }).length;
    var h = '<section class="hero"><div class="card" style="padding:24px 26px">' +
      '<h1><span class="z">From zero</span> to <span class="h">Python hero</span>.</h1>' +
      "<p>" + MAIN.length + " worlds, " + LESSONS.length + " lessons. Every lesson: <b>learn</b> the idea, <b>try</b> live code, <b>predict</b> what it prints, then <b>code</b> a challenge that is checked instantly. Python runs right here in your browser. The second half turns you into someone who can train a medical-imaging AI.</p>" +
      '<div class="row"><a class="btn pri" href="#/l/' + cont.id + '">' + (solvedN ? "Continue: " + esc(cont.title) : "Start World 1") + " →</a>" +
      (dueList().length ? '<a class="btn" href="#/review">🔁 ' + plural(dueList().length, "review") + " due</a>" : "") +
      '<a class="btn ghost" href="#/play">Playground</a></div>' +
      '<p style="margin:16px 0 4px;font-size:.82rem" class="muted">The loop for every challenge:</p><ol class="loop"><li>Read</li><li>Plan in # comments</li><li>Code a small step</li><li>Run / Check (Ctrl+Enter)</li><li>Fix using the line number</li><li>Rewrite from memory later</li></ol>' +
      "</div>" +
      '<div class="card rankcard"><div class="rk">Your rank</div><div class="rn">' + esc(r.name) + "</div>" +
      (r.next ? '<div class="bar"><i style="width:' + Math.round(r.p * 100) + '%"></i></div><div class="nx">Clear World ' + r.nextW.n + " (80% of lessons + its boss) to become <b>" + esc(r.next) + "</b></div>" : '<div class="nx">Every world cleared. You are a Python hero.</div>') +
      '<div class="kpis"><div class="kpi"><b>' + solvedN + "/" + LESSONS.length + '</b><span>lessons</span></div><div class="kpi"><b>' + totalXP() + '</b><span>XP</span></div><div class="kpi"><b>🔥 ' + streak() + '</b><span>day streak</span></div></div>' +
      "</div></section>";
    h += '<a class="card prepcta" href="#/prep"><span class="big">🎯</span><div><b>Interview prep: 3-day sprint</b><span class="muted">Loops, then data shapes, then last year&#39;s sensor-alignment question, in small steps.</span></div><span class="go">Open →</span></a>';
    var arcs = [["foundation", "Foundation", "Worlds 1–6 · from print() to algorithms"], ["hero", "Hero Arc: Python for Medical-Imaging AI", "Worlds 7–13 · NumPy, neural nets from scratch, YOLO on a GPU"]];
    arcs.forEach(function (a) {
      h += '<div class="arc"><h2>' + a[1] + '</h2><span class="sub">' + a[2] + '</span><span class="ln"></span></div><div class="map">';
      WORLDS.filter(function (w) { return w.arc === a[0]; }).forEach(function (w) {
        var st = wstats(w), un = unlocked(w), cur = un && !st.cleared && cont.world === w;
        h += '<a class="wnode' + (un ? "" : " locked") + (st.cleared ? " clear" : "") + (cur ? " cur" : "") + '" href="#/w/' + w.n + '">' +
          '<div class="ring" style="--p:' + Math.round(st.pct * 100) + '"><span>' + (un ? w.icon : "🔒") + "</span></div>" +
          '<div class="wcard"><div class="wk">' + wname(w) + (w.hours ? " · about " + esc(w.hours) : "") + (st.cleared ? ' <span class="tag ok">cleared</span>' : "") + (cur ? ' <span class="tag" style="color:var(--acc)">you are here</span>' : "") + "</div>" +
          "<h3>" + esc(w.title) + "</h3><p>" + esc(w.goal) + "</p>" +
          '<div class="meta"><div class="bar"><i style="width:' + Math.round(st.pct * 100) + '%"></i></div><span>' + st.s + "/" + st.n + "</span><span>· rank: " + esc(w.rank) + "</span></div></div></a>";
      });
      h += "</div>";
    });
    view.innerHTML = h;
  }

  function worldView(n) {
    setNav("map");
    var w = WORLDS.filter(function (x) { return x.n === n; })[0];
    if (!w) return mapView();
    var st = wstats(w), un = unlocked(w);
    var h = '<div class="crumb">' + crumbHome(w) + " › " + wname(w) + "</div>" +
      '<div class="whead"><div class="ic">' + w.icon + '</div><div style="flex:1"><div class="muted" style="font-size:.8rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase">' + wname(w) + " · " + st.s + "/" + st.n + " solved" + (w.arc === "prep" ? "" : " · clear it to become " + esc(w.rank)) + "</div><h1>" + esc(w.title) + "</h1><p>" + esc(w.goal) + "</p></div></div>";
    if (!un) {
      var prev = WORLDS[WORLDS.indexOf(w) - 1];
      h += '<div class="card lockbox"><div class="big">🔒</div><h2>Locked</h2><p class="muted">Clear World ' + prev.n + " (" + esc(prev.title) + ") first: 80% of its lessons including the boss.</p>" +
        '<div class="row" style="justify-content:center"><a class="btn pri" href="#/w/' + prev.n + '">Go to World ' + prev.n + '</a><button class="btn" id="skipBtn">I already know this, unlock it</button></div></div>';
      view.innerHTML = h;
      $("skipBtn").onclick = function () { S.unlocked[w.n] = true; save(); worldView(n); };
      return;
    }
    h += '<div class="llist">';
    w.lessons.forEach(function (l, i) {
      var s = lessonState(l);
      h += '<a class="lrow ' + s + '" href="#/l/' + l.id + '"><span class="num">' + (s === "solved" ? "✓" : i + 1) + "</span><div><div class=\"t\">" + esc(l.title) + '</div><div class="s"><span class="dots">' + dots(l.level) + "</span>" +
        (l.boss ? '<span class="tag boss">BOSS</span>' : "") + (l.kind === "colab" ? '<span class="tag colab">Colab GPU</span>' : l.kind === "project" ? '<span class="tag colab">project</span>' : "") +
        (l.quiz ? "<span>learn · try · predict · code</span>" : "") + '</div></div><span class="xp">+' + lessonXP(l) + " XP</span></a>";
    });
    h += "</div>";
    view.innerHTML = h;
  }

  function lessonView(id, review) {
    setNav(review ? "review" : "map");
    var l = BY_ID[id]; if (!l) return mapView();
    var w = l.world;
    if (!review) { S.last = id; save(); }
    var i = LESSONS.indexOf(l), prev = LESSONS[i - 1], next = LESSONS[i + 1];
    if (prev && prev.world.arc !== w.arc) prev = null;
    if (next && next.world.arc !== w.arc) next = null;
    var step = 0, h = "";
    h += '<div class="lesson"><div><div class="crumb">' + crumbHome(w) + ' › <a href="#/w/' + w.n + '">' + wname(w) + ": " + esc(w.title) + "</a> › Lesson " + (l.idx + 1) + "/" + w.lessons.length + "</div>";
    h += '<div class="lhead"><div class="row"><span class="dots" title="difficulty">' + dots(l.level) + "</span>" + (l.boss ? '<span class="tag boss">BOSS</span>' : "") +
      (l.kind === "run" ? '<span class="tag">auto-checked</span>' : l.kind === "colab" ? '<span class="tag colab">run in Google Colab (GPU)</span>' : '<span class="tag colab">project</span>') +
      '<span class="tag" style="color:var(--acc)">+' + lessonXP(l) + " XP</span>" + (S.solved[id] ? '<span class="tag ok">✓ solved</span>' : "") + "</div><h1>" + esc(l.title) + "</h1></div>";
    if (review) {
      h += '<div class="help" style="border-color:var(--acc2)"><b>🔁 Memory mode.</b> Rewrite this from scratch without looking. The solution is hidden; the plan and hint are still there if you are stuck. Passing pushes the next review further away (' + INTERVALS.join(", ") + " days).</div>";
    } else {
      h += '<section class="step"><div class="sh"><span class="n">' + (++step) + "</span><h2>Learn</h2></div><div class=\"card prose\">" + fmt(l.concept);
      if (l.example) h += '<div style="margin-top:12px"><div class="row" style="margin-bottom:6px"><b>Try it</b><span class="muted" style="font-size:.85rem">Edit this and press Run. Break it on purpose and read the error.</span></div><div id="exEd"></div><div class="ed-bar"><button class="btn blue sm" id="exRun">Run ▶</button><button class="btn sm ghost" id="exReset">Reset</button></div><div id="exOut"></div></div>';
      h += "</div></section>";
      if (l.quiz) {
        var q = S.quiz[id];
        h += '<section class="step quiz' + (q ? " done" : "") + '"><div class="sh"><span class="n">' + (++step) + "</span><h2>Predict</h2><span class=\"x\">+5 XP if right first time</span></div><div class=\"card\"><p style=\"margin:0 0 8px\"><b>" + esc(l.quiz.q) + '</b> Think before you click.</p><pre class="code">' + hl(l.quiz.code) + '</pre><div class="opts" id="opts">' +
          l.quiz.options.map(function (o, k) { return '<button class="opt" data-k="' + k + '">' + esc(o) + "</button>"; }).join("") + '</div><div class="why" id="why"></div></div></section>';
      }
    }
    h += '<section class="step' + (S.solved[id] && !review ? " done" : "") + '"><div class="sh"><span class="n">' + (++step) + "</span><h2>" + (l.kind === "run" ? "Code the challenge" : l.kind === "colab" ? "Do it in Colab" : "Your project") + '</h2></div><div class="card">';
    h += '<div class="task prose">' + fmt(l.task) + "</div>";
    if (l.kind !== "project") h += '<div id="chEd"></div>';
    h += '<div class="ed-bar">';
    if (l.kind === "run") h += '<button class="btn pri" id="chCheck">Check ✓ <kbd>Ctrl+Enter</kbd></button><button class="btn blue" id="chRun">Run ▶</button>';
    else h += '<button class="btn pri" id="chDone">' + (S.solved[id] ? "✓ Done (click to undo)" : "Mark as done") + "</button>";
    h += '<button class="btn sm" data-tog="hp">Plan</button><button class="btn sm" data-tog="hh" id="bHint">Hint</button>';
    if (l.solution && !review) h += '<button class="btn sm" data-tog="hs" id="bSol">Solution</button>';
    h += '<span class="sp"></span>';
    if (l.kind !== "project") h += '<button class="btn sm ghost" id="chCopy">Copy</button><button class="btn sm ghost" id="chReset">Reset</button>';
    if (l.kind !== "run") h += '<a class="btn sm" href="https://colab.research.google.com/#create=true" target="_blank" rel="noopener">Open Colab ↗</a>';
    h += '</div><div id="chOut"></div>';
    h += '<div class="help" id="hp" hidden><b>Plan</b><ol>' + (l.plan || []).map(function (p) { return "<li>" + inl(p) + "</li>"; }).join("") + "</ol></div>";
    h += '<div class="help" id="hh" hidden><b>Hint</b><p style="margin:4px 0">' + inl(l.hint) + "</p></div>";
    if (l.solution && !review) h += '<div class="help" id="hs" hidden><b>Solution</b> <span class="muted">(understand it, then Reset and type it yourself)</span><pre class="code">' + hl(l.solution) + "</pre></div>";
    if (l.expect) h += '<p style="margin:12px 0 4px"><b>Expected output (roughly)</b></p><pre class="code expect">' + esc(l.expect) + "</pre>";
    if (l.checklist) h += '<p style="margin:12px 0 4px"><b>You are done when</b></p><ul style="margin:0 0 0 1.2em;padding:0">' + l.checklist.map(function (c) { return "<li>" + inl(c) + "</li>"; }).join("") + "</ul>";
    h += "</div></section>";
    h += '<div class="pager">' + (prev ? '<a class="btn ghost" href="#/l/' + prev.id + '">← ' + esc(prev.title) + "</a>" : "<span></span>") +
      (next ? '<a class="btn' + (S.solved[id] ? " pri" : "") + '" id="nextBtn" href="#/l/' + next.id + '">' + esc(next.title) + " →</a>" : '<a class="btn pri" href="' + (w.arc === "prep" ? "#/prep" : "#/") + '">Back to ' + (w.arc === "prep" ? "the prep plan" : "the map") + ' 🏆</a>') + "</div>";
    h += '</div><aside class="lside"><div class="card"><h3>' + wname(w) + '</h3><div class="mini">' +
      w.lessons.map(function (x, k) { return '<a class="' + lessonState(x) + (x === l ? " on" : "") + '" href="#/l/' + x.id + '"><span class="d"></span>' + (k + 1) + ". " + esc(x.title) + "</a>"; }).join("") +
      '</div></div><div class="card" style="font-size:.84rem"><h3>Editor keys</h3><div class="muted">Ctrl+Enter check · Tab / Shift+Tab indent · Ctrl+/ comment · Enter keeps indentation</div></div></aside></div>';
    view.innerHTML = h;

    // example editor
    if (l.example && !review) {
      var exEd = new Editor($("exEd"), { value: l.example, minLines: 3, label: "Example code", onSubmit: function () { $("exRun").click(); } });
      $("exRun").onclick = function () {
        $("exOut").innerHTML = '<div class="out muted">' + (PY.ready ? "Running…" : "Loading Python in your browser (first time takes 10-20 s)…") + "</div>";
        pyRun(exEd.get(), "", "run").then(function (r) { $("exOut").innerHTML = outHTML(r, "run"); });
      };
      $("exReset").onclick = function () { exEd.set(l.example); $("exOut").innerHTML = ""; };
    }
    // quiz
    if (l.quiz && !review) {
      var paint = function () {
        var q = S.quiz[id]; if (!q) return;
        document.querySelectorAll("#opts .opt").forEach(function (b) {
          var k = +b.dataset.k; b.disabled = true;
          if (k === l.quiz.answer) b.classList.add("right"); else if (k === q.pick) b.classList.add("wrong");
        });
        $("why").innerHTML = (q.first ? '<b style="color:var(--ok)">Correct!</b> ' : '<b style="color:var(--bad)">Not quite.</b> ') + inl(l.quiz.why);
      };
      $("opts").onclick = function (e) {
        var b = e.target.closest(".opt"); if (!b || S.quiz[id]) return;
        var k = +b.dataset.k, right = k === l.quiz.answer;
        award(function () { S.quiz[id] = { pick: k, first: right }; return right ? 5 : 0; });
        save(); paint();
        if (right) toast("Correct! <b>+5 XP</b>");
      };
      paint();
    }
    // challenge
    var store = review ? S.rcode : S.code;
    var chEd = null;
    if (l.kind !== "project") {
      chEd = new Editor($("chEd"), { value: store[id] != null ? store[id] : l.starter, minLines: 6, label: "Challenge code",
        onChange: function (v) { store[id] = v; save(); }, onSubmit: function () { if (l.kind === "run") check(); } });
    }
    var gate = function () {
      var t = S.tries[id] || 0, free = l.kind !== "run" || (S.solved[id] && !review);
      var bh = $("bHint"), bs = $("bSol");
      if (bh) { bh.disabled = !(free || t >= 1 || review); bh.textContent = bh.disabled ? "Hint (after 1 check)" : "Hint"; }
      if (bs) { bs.disabled = !(free || t >= 2); bs.textContent = bs.disabled ? "Solution (after 2 checks)" : "Solution"; }
    };
    gate();
    view.querySelectorAll("[data-tog]").forEach(function (b) { b.onclick = function () { var el = $(b.dataset.tog); el.hidden = !el.hidden; }; });
    function check() {
      var btn = $("chCheck"); btn.disabled = true;
      $("chOut").innerHTML = '<div class="out muted">' + (PY.ready ? "Checking…" : "Loading Python in your browser (first time takes 10-20 s)…") + "</div>";
      pyRun(chEd.get(), l.tests, "check").then(function (r) {
        btn.disabled = false;
        if (r.status === "pass") {
          var g = solve(l, review);
          $("chOut").innerHTML = outHTML(r, "check").replace("✓ All checks passed!", "✓ All checks passed!" + (g ? " +" + g + " XP." : "") + (review ? " Locked in for longer." : " Tomorrow, try rewriting it from memory (it will show up in Review)."));
          if (g) { toast("Solved! <b>+" + g + " XP</b>"); confetti(); }
          var nb = $("nextBtn"); if (nb) { nb.classList.add("pri"); }
          view.querySelectorAll(".step")[view.querySelectorAll(".step").length - 1].classList.add("done");
          refreshSide(l);
        } else {
          if (!S.solved[id] || review) S.tries[id] = (S.tries[id] || 0) + 1;
          save(); $("chOut").innerHTML = outHTML(r, "check"); refreshSide(l);
        }
        gate();
      });
    }
    if ($("chCheck")) $("chCheck").onclick = check;
    if ($("chRun")) $("chRun").onclick = function () {
      $("chOut").innerHTML = '<div class="out muted">' + (PY.ready ? "Running…" : "Loading Python in your browser (first time takes 10-20 s)…") + "</div>";
      pyRun(chEd.get(), "", "run").then(function (r) { $("chOut").innerHTML = outHTML(r, "run"); });
    };
    if ($("chDone")) $("chDone").onclick = function () {
      if (S.solved[id]) { delete S.solved[id]; save(); topbar(); lessonView(id); return; }
      var g = solve(l); toast("Done! <b>+" + g + " XP</b>"); confetti(); lessonView(id);
    };
    if ($("chReset")) $("chReset").onclick = function () { chEd.set(l.starter); delete store[id]; save(); $("chOut").innerHTML = ""; };
    if ($("chCopy")) $("chCopy").onclick = function () {
      var b = $("chCopy");
      try { navigator.clipboard.writeText(chEd.get()).then(function () { b.textContent = "Copied ✓"; setTimeout(function () { b.textContent = "Copy"; }, 1300); }); } catch (e) { b.textContent = "Select and copy"; }
    };
  }
  function refreshSide(l) {
    document.querySelectorAll(".mini a").forEach(function (a, k) {
      var x = l.world.lessons[k]; a.className = lessonState(x) + (x === l ? " on" : "");
    });
  }

  function reviewView() {
    setNav("review");
    var due = dueList(), now = Date.now();
    var later = Object.keys(S.rev).filter(function (id) { return BY_ID[id] && BY_ID[id].kind === "run" && S.rev[id].due > now; }).sort(function (a, b) { return S.rev[a].due - S.rev[b].due; });
    var h = '<div class="whead"><div class="ic">🔁</div><div><h1>Review: rewrite from memory</h1><p>Solving once is not knowing. Each challenge you solve comes back after ' + INTERVALS.join(", ") + " days. Rewrite it from a blank starter; pass and it comes back later; this is spaced repetition, the most reliable way to make skills stick.</p></div></div>";
    if (!due.length) h += '<div class="card empty"><div class="big">✨</div><p>Nothing due right now.' + (later.length ? " Next review: <b>" + esc(BY_ID[later[0]].title) + "</b> in " + Math.max(1, Math.round((S.rev[later[0]].due - now) / 3600000)) + " h." : " Solve some challenges first.") + '</p><a class="btn pri" href="#/l/' + continueTarget().id + '">Continue the quest →</a></div>';
    else {
      h += '<h2 style="font-size:1.05rem">Due now (' + due.length + ')</h2><div class="grid2">';
      due.forEach(function (id) { var l = BY_ID[id]; h += '<div class="card rv"><span class="muted" style="font-size:.8rem">' + wname(l.world) + " · review #" + (S.rev[id].box + 1) + "</span><h3>" + esc(l.title) + '</h3><div><a class="btn pri sm" href="#/l/' + id + '/review">Rewrite from memory →</a></div></div>'; });
      h += "</div>";
    }
    if (later.length) {
      h += '<h2 style="font-size:1.05rem;margin-top:26px">Coming up</h2><div class="llist">';
      later.slice(0, 12).forEach(function (id) {
        var d = Math.ceil((S.rev[id].due - now) / DAY);
        h += '<a class="lrow solved" href="#/l/' + id + '/review"><span class="num">✓</span><div><div class="t">' + esc(BY_ID[id].title) + '</div><div class="s">' + wname(BY_ID[id].world) + '</div></div><span class="xp" style="color:var(--mute)">in ' + plural(d, "day") + "</span></a>";
      });
      h += "</div>";
    }
    view.innerHTML = h;
  }

  var SNIPS = {
    "Hello": 'name = "Hero"\nfor i in range(3):\n    print(f"Hello, {name}! #{i + 1}")\n',
    "Fibonacci": "def fib(n):\n    a, b = 0, 1\n    for _ in range(n):\n        a, b = b, a + b\n    return a\n\nprint([fib(i) for i in range(15)])\n",
    "NumPy image": "import numpy as np\n\n# a 9x9 'scan' with a bright square in the middle\nimg = np.zeros((9, 9), dtype=int)\nimg[3:6, 3:6] = 255\nfor row in img:\n    print(''.join('#' if v > 128 else '.' for v in row))\nprint('mean intensity:', img.mean())\n",
    "Timer": "import time\nt = time.time()\ntotal = sum(i * i for i in range(1_000_000))\nprint(total, 'in', round(time.time() - t, 3), 's')\n"
  };
  function playView() {
    setNav("play");
    view.innerHTML = '<div class="whead"><div class="ic">🧪</div><div><h1>Playground</h1><p>Free space to experiment. Anything you import that Pyodide ships (numpy, pandas, scipy, scikit-learn, matplotlib…) loads automatically. Your code is saved here.</p></div></div>' +
      '<div class="card"><div class="row" style="margin-bottom:10px"><span class="muted" style="font-size:.85rem">Load an example:</span>' + Object.keys(SNIPS).map(function (k) { return '<button class="btn sm ghost" data-snip="' + esc(k) + '">' + esc(k) + "</button>"; }).join("") + '</div><div id="pgEd"></div>' +
      '<div class="ed-bar"><button class="btn pri" id="pgRun">Run ▶ <kbd>Ctrl+Enter</kbd></button><button class="btn" id="pgStop">Stop</button><span class="sp"></span><button class="btn sm ghost" id="pgClear">Clear output</button></div><div id="pgOut"></div></div>';
    var ed = new Editor($("pgEd"), { value: S.play != null ? S.play : SNIPS["Hello"], minLines: 14, label: "Playground code", onChange: function (v) { S.play = v; save(); }, onSubmit: function () { $("pgRun").click(); } });
    view.querySelectorAll("[data-snip]").forEach(function (b) { b.onclick = function () { ed.set(SNIPS[b.dataset.snip]); }; });
    $("pgRun").onclick = function () {
      $("pgOut").innerHTML = '<div class="out muted">' + (PY.ready ? "Running…" : "Loading Python in your browser (first time takes 10-20 s)…") + "</div>";
      pyRun(ed.get(), "", "run", 30000).then(function (r) { $("pgOut").innerHTML = outHTML(r, "run"); });
    };
    $("pgStop").onclick = function () { pyRestart("Stopped by you. Python restarted."); };
    $("pgClear").onclick = function () { $("pgOut").innerHTML = ""; };
  }

  function prepView() {
    setNav("prep");
    var all = [];
    PREP.forEach(function (w) { all = all.concat(w.lessons); });
    var left = all.filter(function (l) { return !S.solved[l.id]; }), next = left[0], done = all.length - left.length;
    var h = '<section class="hero"><div class="card" style="padding:24px 26px">' +
      '<h1><span class="h">Interview prep</span>: 3-day sprint</h1>' +
      "<p>Everything Python you need for the interview, in small steps. Each step is <b>learn</b> (read it slowly, run the example and change it), <b>predict</b> (guess the output before clicking), then <b>code</b> a tiny challenge. Day 3 builds last year's question, <i>align sensor readings to fixed time intervals</i>, from four small pieces.</p>" +
      '<div class="row">' + (next ? '<a class="btn pri" href="#/l/' + next.id + '">' + (done ? "Continue: " : "Start: ") + esc(next.title) + " →</a>" : '<span class="tag ok">All done. Do the mock again from a blank page.</span>') +
      '<a class="btn ghost" href="#/play">Playground</a></div>' +
      '<p style="margin:16px 0 4px;font-size:.82rem" class="muted">Before typing ANY loop, answer the 3 questions in # comments:</p><ol class="loop"><li>Remember: what do I keep track of? (before the loop)</li><li>Each item: what do I do with one item? (inside)</li><li>Answer: what do I give back? (after)</li></ol>' +
      "</div>" +
      '<div class="card rankcard"><div class="rk">Your plan</div>' +
      '<div class="nx" style="margin-top:6px"><b>Fri · Day 1</b> loops, the 3 questions<br><b>Sat · Day 2</b> tuples, dicts, functions, text<br><b>Sun · Day 3</b> the interview question + mock<br><b>Mon</b> interview. Re-read Day 3 step 8 only.</div>' +
      '<div class="kpis"><div class="kpi"><b>' + done + "/" + all.length + '</b><span>steps</span></div></div>' +
      '<div class="nx">Stuck 10 minutes? Open <b>Plan</b>, then <b>Hint</b>. Read the solution only after 2 tries, then Reset and type it yourself.</div>' +
      "</div></section>";
    h += '<div class="arc"><h2>The three days</h2><span class="sub">about 4–5 focused hours each</span><span class="ln"></span></div><div class="map">';
    PREP.forEach(function (w) {
      var st = wstats(w), cur = next && next.world === w;
      h += '<a class="wnode' + (st.s === st.n ? " clear" : "") + (cur ? " cur" : "") + '" href="#/w/' + w.n + '">' +
        '<div class="ring" style="--p:' + Math.round(st.pct * 100) + '"><span>' + w.icon + "</span></div>" +
        '<div class="wcard"><div class="wk">' + wname(w) + (cur ? ' <span class="tag" style="color:var(--acc)">you are here</span>' : "") + "</div>" +
        "<h3>" + esc(w.title) + "</h3><p>" + esc(w.goal) + "</p>" +
        '<div class="meta"><div class="bar"><i style="width:' + Math.round(st.pct * 100) + '%"></i></div><span>' + st.s + "/" + st.n + "</span></div></div></a>";
    });
    view.innerHTML = h + "</div>";
  }

  /* ------------------------------------------------------------ router */
  function route() {
    editors = [];
    var h = location.hash.replace(/^#\/?/, "").split("/");
    if (h[0] === "w") worldView(+h[1]);
    else if (h[0] === "l") lessonView(h[1], h[2] === "review");
    else if (h[0] === "review") reviewView();
    else if (h[0] === "play") playView();
    else if (h[0] === "prep") prepView();
    else mapView();
    topbar();
    window.scrollTo(0, 0);
  }
  window.addEventListener("hashchange", route);

  /* ------------------------------------------------------------ footer + theme */
  $("themeBtn").onclick = function () {
    var cur = document.documentElement.dataset.theme === "light" ? "dark" : "light";
    document.documentElement.dataset.theme = cur;
    try { localStorage.setItem("pq-theme", cur); } catch (e) {}
  };
  $("exportBtn").onclick = function () {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([JSON.stringify(S, null, 1)], { type: "application/json" }));
    a.download = "python-quest-progress-" + new Date().toISOString().slice(0, 10) + ".json"; a.click();
  };
  $("importBtn").onclick = function () { $("importFile").click(); };
  $("importFile").onchange = function (e) {
    var f = e.target.files[0]; if (!f) return;
    f.text().then(function (t) {
      try {
        var o = JSON.parse(t); if (!o || typeof o.solved !== "object") throw 0;
        S = blank(); for (var k in S) if (o[k] != null) S[k] = o[k];
        save(true); route(); toast("Progress imported ✓");
      } catch (x) { toast("That file is not a Python Quest progress file."); }
    });
    e.target.value = "";
  };
  $("unlockBtn").onclick = function () { S.unlockAll = !S.unlockAll; save(); route(); toast(S.unlockAll ? "All worlds unlocked" : "Worlds lock again until cleared"); };
  $("resetBtn").onclick = function () {
    if (!confirm("Erase ALL your progress, code and XP in this browser? This cannot be undone. (Export first if you want a backup.)")) return;
    S = blank(); save(true); route();
  };
  route();
})();
