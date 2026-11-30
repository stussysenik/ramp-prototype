"""Ramp prototype — single-file FastHTML mock of the constrained commitment shell."""

from fasthtml.common import (
    Div, Span, Button, Input, Form, Title, Style, Meta, Link, Script,
    P, H1, Ol, Li, A, Iframe, B, Br, Hr, Ul, Section, Header, Footer, Nav, Aside, Main,
    Article, Details, Summary, Code, Pre, Label, Select, Option, Dialog, Figure,
    fast_app,
)

_CSS = Style("""
:root{
  --canvas:#fff;
  --ink:#000;
  --ink-2:rgba(0,0,0,.64);
  --ink-3:rgba(0,0,0,.56);
  --ink-4:rgba(0,0,0,.44);
  --line:rgba(0,0,0,.10);
  --line-2:rgba(0,0,0,.18);
  --hover:rgba(0,0,0,.05);
  --press:rgba(0,0,0,.09);
  --sans:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;
  --mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
}
*{box-sizing:border-box}
html,body{height:100%}
body{margin:0;background:var(--canvas);color:var(--ink);font:400 12px/1.45 var(--sans);-webkit-font-smoothing:antialiased;font-variant-numeric:tabular-nums}
button,input{font:inherit;color:inherit}
button{background:none;border:0;padding:0;cursor:pointer}
:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
.num{font-variant-numeric:tabular-nums}
.app{height:100vh;min-height:660px;display:grid;grid-template-rows:40px minmax(0,1fr) 28px}
.topbar{display:flex;align-items:center;gap:16px;padding:0 16px;border-bottom:1px solid var(--line)}
.brand{font-size:14px;font-weight:600;letter-spacing:-.02em}
.crumb{display:flex;gap:6px;color:var(--ink-3)}
.crumb .slash{color:var(--ink-4)}
.topstate{margin-left:auto;display:flex;gap:16px;color:var(--ink-2)}
.topstate b{font-weight:600;color:var(--ink)}
.shellgrid{display:grid;grid-template-columns:184px minmax(0,1fr) 296px;min-height:0}
.rail{border-right:1px solid var(--line);padding:16px 8px 12px;display:flex;flex-direction:column;gap:2px;overflow:auto}
.rail-label{padding:0 8px 6px;color:var(--ink-4);font-size:11px}
.rail-item{display:grid;grid-template-columns:10px 1fr auto;align-items:center;gap:8px;width:100%;height:28px;padding:0 8px;border-radius:4px;text-align:left;color:var(--ink-2)}
.rail-item:hover{background:var(--hover)}
.rail-item.is-on{background:var(--press);color:var(--ink);font-weight:500}
.glyph{width:6px;height:6px;border-radius:1px;background:var(--ink-4)}
.rail-item.is-on .glyph{background:var(--ink)}
.count{color:var(--ink-4);font-size:11px}
.rail-sep{height:1px;background:var(--line);margin:12px 8px}
.meter{height:3px;margin:4px 8px 0;background:var(--press);border-radius:2px;overflow:hidden}
.meter-fill{display:block;width:71%;height:100%;background:var(--ink)}
.meter-caption{padding:6px 8px 0;color:var(--ink-2);font-size:11px}
.rail-note{padding:10px 8px 0;color:var(--ink-4);font-size:11px;line-height:1.4}
.work{display:grid;grid-template-rows:auto auto minmax(0,1fr);min-width:0;min-height:0}
.work-head{display:flex;align-items:center;gap:12px;padding:14px 16px 10px}
.work-title{font-size:14px;font-weight:600;letter-spacing:-.01em}
.work-hint{color:var(--ink-4);font-size:11px}
.filters{margin-left:auto;display:flex;gap:2px}
.filters button{height:24px;padding:0 9px;border-radius:4px;color:var(--ink-3);font-size:11px}
.filters button:hover{background:var(--hover)}
.filters button.is-on{background:var(--press);color:var(--ink);font-weight:500}
.table{padding:0 16px;overflow:auto}
.thead,.row{display:grid;grid-template-columns:minmax(0,1fr) 88px 72px 76px;gap:8px;align-items:center}
.thead{height:24px;color:var(--ink-4);font-size:11px;border-bottom:1px solid var(--line)}
.lbl-narrow{display:none}
.row{width:100%;height:30px;text-align:left;border-radius:4px;color:var(--ink-2);position:relative}
.row:hover{background:var(--hover)}
.row.is-on{background:var(--press);color:var(--ink)}
.row.is-on:before{content:"";position:absolute;left:-16px;top:6px;bottom:6px;width:2px;background:var(--ink)}
.cell{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.cell-main{color:var(--ink)}
.row.is-on .cell-main{font-weight:500}
.cell-dim{color:var(--ink-3);font-size:11px}
.state{display:flex;align-items:center;gap:6px;font-size:11px}
.dot{width:6px;height:6px;background:var(--ink);border-radius:1px;display:inline-block;flex:none}
.dot.blocked{background:transparent;border:1px solid var(--ink-3)}
.dot.held{background:var(--ink-4)}
.shell{border-top:1px solid var(--line);padding:10px 16px 12px;background:var(--canvas);display:flex;flex-direction:column;min-height:0}
.shell-head{display:flex;align-items:center;gap:8px;margin-bottom:6px}
.shell-head .eyebrow{color:var(--ink-4);font-size:11px}
.shell-head .hintline{margin-left:auto;color:var(--ink-4);font-size:11px}
.out{font:400 11px/1.6 var(--mono);color:var(--ink-3);flex:1;min-height:96px;overflow:auto}
.o-line{white-space:pre-wrap}
.o-line.cmd{color:var(--ink)}
.o-line.err{color:var(--ink)}
.promptline{display:flex;align-items:center;gap:8px;margin-top:8px;font:400 12px/1.4 var(--mono)}
.prompt{color:var(--ink-4)}
.promptinput{border:0;outline:0;flex:1;min-width:0;background:transparent;font:400 12px/1.4 var(--mono)}
.promptinput::placeholder{color:var(--ink-4)}
.panel{border-left:1px solid var(--line);padding:14px 16px 12px;display:flex;flex-direction:column;min-height:0;overflow:auto}
.panel-head{display:flex;align-items:center;justify-content:space-between}
.eyebrow{color:var(--ink-4);font-size:11px}
.selid{font:400 11px var(--mono);color:var(--ink-4)}
.action{margin-top:10px;font-size:14px;font-weight:600;letter-spacing:-.01em}
.action-meta{margin-top:2px;color:var(--ink-3);font-size:11px}
.rule{height:1px;background:var(--line);margin:14px 0}
.why{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:8px}
.why li{display:grid;grid-template-columns:16px 1fr;gap:8px;color:var(--ink-2);font-size:11px;line-height:1.45}
.why .n{font:400 11px var(--mono);color:var(--ink-4)}
.field{margin-bottom:14px}
.field-label{color:var(--ink-4);font-size:11px;margin-bottom:6px}
.chip{display:inline-flex;align-items:center;height:24px;padding:0 8px;border:1px solid var(--line-2);border-radius:4px;font-size:11px;color:var(--ink-2)}
.seg{display:inline-flex;border:1px solid var(--line-2);border-radius:4px;overflow:hidden}
.seg button{height:24px;padding:0 9px;font-size:11px;color:var(--ink-3);border-right:1px solid var(--line);background:none}
.seg button:last-child{border-right:0}
.seg button:hover{background:var(--hover)}
.seg button.is-on{background:var(--press);color:var(--ink);font-weight:500}
.primary{height:30px;width:100%;border-radius:4px;background:var(--ink);color:#fff;font-size:12px;font-weight:500}
.primary:hover{background:rgba(0,0,0,.84)}
.primary:active{transform:scale(.99)}
.rules{display:grid;gap:4px;color:var(--ink-2);font-size:11px}
.panel-foot{margin-top:auto;padding-top:12px;color:var(--ink-4);font-size:11px}
.statusbar{display:flex;align-items:center;gap:16px;padding:0 16px;border-top:1px solid var(--line);color:var(--ink-4);font-size:11px}
.statusbar .right{margin-left:auto}
@media (max-width:900px){
  .app{display:block;height:auto;min-height:0}
  .topbar{height:40px;gap:10px}
  .crumb{display:none}
  .topstate{gap:10px}
  .topstate span:nth-child(n+3){display:none}
  .shellgrid{display:block}
  .rail{border-right:0;border-bottom:1px solid var(--line);flex-direction:row;flex-wrap:wrap;gap:3px;overflow:visible;padding:8px}
  .rail-label,.rail-sep,.meter,.meter-caption,.rail-note{display:none}
  .rail-item{flex:0 0 calc(50% - 2px);white-space:nowrap;grid-template-columns:10px 1fr auto;padding:0 6px}
  .work{display:block}
  .work-head{flex-wrap:wrap}
  .filters{margin-left:0;width:100%}
  .shell-head .hintline{display:none}
  .thead,.row{grid-template-columns:minmax(0,1fr) 72px 64px}
  .thead .c4,.row .c4{display:none}
  .lbl-wide{display:none}
  .lbl-narrow{display:inline}
  .row.is-on:before{left:-8px}
  .work-head{padding:12px 8px 8px}
  .table,.shell{padding-left:8px;padding-right:8px}
  .panel{border-left:0;border-top:1px solid var(--line)}
  .statusbar{height:28px}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
""")

app, rt = fast_app(
    pico=False,
    hdrs=(
        Meta(name="charset", content="utf-8"),
        Meta(name="viewport", content="width=device-width, initial-scale=1"),
        Link(rel="preconnect", href="https://fonts.googleapis.com"),
        Link(rel="preconnect", href="https://fonts.gstatic.com", crossorigin=True),
        Link(rel="stylesheet", href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap"),
        _CSS,
        Script(src="https://cdn.jsdelivr.net/npm/htmx.org@2.0.7/dist/htmx.js"),
    ),
    htmlkw={"lang": "en"},
)

_FRAMEWORKS = [
    ["Constraint", "One open loop per destination"],
    ["Habit stack", "Attach a new act to an existing cue"],
    ["Smallest step", "Reduce to a two-minute action"],
    ["Dependency", "Name the blocker before the task"],
    ["Two-minute rule", "Under two minutes, do it now"],
]
_LOGS = [
    ["16:42", "Taken — Lay clothes (p02)"],
    ["16:10", "Held — Book dentist (p05)"],
    ["Yesterday", "Framework set to Constraint"],
    ["Yesterday", "Checkpoint 04 Dec added to Launch"],
]
_DESTS = [
    ["Launch", "3 promises · ship 12 Dec"],
    ["Health", "2 promises · next 01 Dec"],
    ["Writing", "1 promise · next 06 Dec"],
]
_CPS = [
    ["01 Dec", "Book dentist"],
    ["02 Dec", "Run three times"],
    ["04 Dec", "Rewrite launch notes"],
    ["06 Dec", "Read two papers"],
]
_P = [
    {"id": "p01", "name": "Rewrite launch notes", "dest": "Launch", "cp": "04 Dec", "state": "Active", "next": "Draft outline", "mins": 20, "frame": "Constraint → smallest step", "why": ["Destination — launch, ship 12 Dec", "Checkpoint — outline due 04 Dec", "Constraint — one open loop per destination"]},
    {"id": "p02", "name": "Run three times this week", "dest": "Health", "cp": "02 Dec", "state": "Active", "next": "Lay clothes", "mins": 5, "frame": "Habit stack → cue then act", "why": ["Destination — health, three runs", "Checkpoint — first run 02 Dec", "Constraint — attach to morning cue"]},
    {"id": "p03", "name": "Read two papers", "dest": "Writing", "cp": "06 Dec", "state": "Active", "next": "Read paper", "mins": 25, "frame": "Smallest step → open first page", "why": ["Destination — writing, two reviews", "Checkpoint — notes 06 Dec", "Constraint — one paper at a time"]},
    {"id": "p04", "name": "Publish launch notes", "dest": "Launch", "cp": "—", "state": "Blocked", "next": "Unblock outline", "mins": 0, "frame": "Dependency → name blocker", "why": ["Destination — launch, ship 12 Dec", "Checkpoint — none set", "Constraint — blocked by missing outline"]},
    {"id": "p05", "name": "Book dentist", "dest": "Health", "cp": "01 Dec", "state": "Held", "next": "Book dentist", "mins": 3, "frame": "Two-minute rule → do now", "why": ["Destination — health, preventive care", "Checkpoint — call by 01 Dec", "Constraint — under two minutes"]},
]
_VIEWS = ["promises", "destinations", "checkpoints", "frameworks", "log"]
_HINTS = {
    "promises": "constrained to destinations",
    "destinations": "where promises terminate",
    "checkpoints": "dated commitments",
    "frameworks": "reasoning patterns",
    "log": "recent writes",
}
_STATE = {
    "promises": [dict(p) for p in _P],
    "view": "promises",
    "filter": "all",
    "selected": "p01",
    "horizon": "Now",
    "energy": "Mid",
    "out": [
        ("waypoint / personal · 5 of 7 slots", ""),
        ("› next", "cmd"),
        ("  Draft outline · 20 min · p01", "cmd"),
        ("  — Destination — launch, ship 12 Dec", "cmd"),
        ("  — Checkpoint — outline due 04 Dec", "cmd"),
        ("  — Constraint — one open loop per destination", "cmd"),
        ("  framework: Constraint → smallest step", "cmd"),
    ],
}

_L = {
    "destinations": _DESTS,
    "checkpoints": _CPS,
    "frameworks": _FRAMEWORKS,
    "log": _LOGS,
}


def _cur():
    return next(p for p in _STATE["promises"] if p["id"] == _STATE["selected"])


def _topbar():
    counts = {"Active": 0, "Blocked": 0, "Held": 0}
    for p in _STATE["promises"]:
        if p["state"] in counts:
            counts[p["state"]] += 1
    next_cp = min((p["cp"] for p in _STATE["promises"] if p["cp"] != "—"), default="—")
    return Div(
        Div("Waypoint", cls="brand"),
        Div(Span("personal"), Span("/", cls="slash"), Span(_STATE["view"]), cls="crumb"),
        Div(
            Span(B(str(counts["Active"])), " active"),
            Span(B(str(counts["Blocked"])), " blocked"),
            Span(B(str(counts["Held"])), " held"),
            Span("next checkpoint ", B(next_cp)),
            cls="topstate num",
        ),
        cls="topbar",
    )


def _rail():
    items = [
        ("promises", len(_STATE["promises"])),
        ("destinations", len(_DESTS)),
        ("checkpoints", len(_CPS)),
        ("frameworks", len(_FRAMEWORKS)),
        ("log", len(_LOGS)),
    ]
    groups = [Div("Workspace", cls="rail-label"), *[
        Button(
            Span(cls="glyph"),
            Span(v.capitalize()),
            Span(str(n), cls="count num"),
            cls=f"rail-item{' is-on' if _STATE['view'] == v else ''}",
            hx_post="/shell/view",
            hx_vals={"view": v},
            hx_target="#app",
            hx_swap="outerHTML",
        )
        for v, n in items
    ]]
    groups.append(Div(cls="rail-sep"))
    groups.append(Div("Commitments", cls="rail-label"))
    open_n = len(_STATE["promises"])
    groups.append(Div(Span(cls="meter-fill", style=f"width:{open_n / 7 * 100}%"), cls="meter"))
    groups.append(Div(f"{open_n} of 7 slots", cls="meter-caption num"))
    groups.append(Div("One open loop per destination", cls="rail-note"))
    return Div(*groups, cls="rail")


def _filters():
    groups = []
    for f in ("all", "active", "blocked", "held"):
        groups.append(
            Button(
                f.capitalize(),
                cls=f"flt{' is-on' if _STATE['filter'] == f else 'flt'}",
                hx_post="/shell/filter",
                hx_vals={"filter": f},
                hx_target="#app",
                hx_swap="outerHTML",
            )
        )
    return Div(*groups, cls="filters")


def _thead():
    return Div(
        Div("Promise"),
        Div(Div(Span("Destination", cls="lbl-wide"), Span("Dest", cls="lbl-narrow")), cls="cell-dim"),
        Div(Div(Span("Checkpoint", cls="lbl-wide"), Span("CP", cls="lbl-narrow")), cls="cell-dim"),
        Div("State", cls="cell-dim c4"),
        cls="thead",
    )


def _rows():
    items = []
    if _STATE["view"] == "promises":
        for p in [p for p in _STATE["promises"] if _STATE["filter"] == "all" or p["state"].lower() == _STATE["filter"]]:
            items.append(
                Button(
                    Span(p["name"], cls="cell cell-main"),
                    Span(p["dest"], cls="cell cell-dim"),
                    Span(p["cp"], cls="cell cell-dim num"),
                    Span(Span(cls=f"dot {p['state'].lower()}"), p["state"], cls="cell state c4"),
                    cls=f"row{' is-on' if p['id'] == _STATE['selected'] else ''}",
                    hx_post="/shell/select",
                    hx_vals={"id": p["id"]},
                    hx_target="#app",
                    hx_swap="outerHTML",
                )
            )
        if not items:
            items.append(Div("No records match this filter — try All", cls="row cell-dim", style="height:60px"))
    else:
        for a, b in _L[_STATE["view"]]:
            items.append(Div(Span(a, cls="cell cell-main"), Span(b, cls="cell cell-dim", **{"grid-column": "2 / span 2"}), cls="row"))
    return Div(*items, id="rows")


def _work():
    view = _STATE["view"]
    head = Div(
        Span(view.capitalize(), cls="work-title"),
        Span(_HINTS[view], cls="work-hint"),
        _filters() if view == "promises" else Div(),
        cls="work-head",
    )
    table = Div(_thead(), _rows(), cls="table")
    shell = Div(
        Div(Span("Shell", cls="eyebrow"), Span("help · next · show <view> · hold <id> · frame <name> · clear", cls="hintline"), cls="shell-head"),
        _out(),
        _prompt(),
        cls="shell",
    )
    return Div(head, table, shell, cls="work")


def _out():
    lines = [Div(t, cls=("o-line " + c).strip()) for t, c in _STATE["out"]]
    return Div(*lines, cls="out", id="out", **{"aria-live": "polite"})


def _prompt():
    return Form(
        Span("›", cls="prompt"),
        Input(name="cmd", id="input", cls="promptinput", placeholder="next", **{"aria-label": "Shell command"}),
        cls="promptline",
        hx_post="/shell/cmd",
        hx_target="#app",
        hx_swap="outerHTML",
    )


def _panel():
    p = _cur()
    why = [Li(Div(Span(f"0{i + 1}", cls="n"), w)) for i, w in enumerate(p["why"])]
    return Aside(
        Div(Span("Next action", cls="eyebrow"), Span(p["id"], cls="selid"), cls="panel-head"),
        Div(p["next"], cls="action"),
        Div(f"{p['mins']} min · {p['name']}", cls="action-meta"),
        Div(cls="rule"),
        Div(Div("Because", cls="eyebrow"), Ol(*why, cls="why"), Div(cls="rule")),
        Div(Div("Framework", cls="field-label"), Span(p["frame"], cls="chip"), cls="field"),
        Div(Div("Horizon", cls="field-label"), Div(
            Button("Now", cls=f"segbtn{' is-on' if _STATE['horizon'] == 'Now' else ''}", hx_post="/shell/seg", hx_vals={"seg": "horizon", "val": "Now"}, hx_target="#app", hx_swap="outerHTML"),
            Button("Week", cls="segbtn", hx_post="/shell/seg", hx_vals={"seg": "horizon", "val": "Week"}, hx_target="#app", hx_swap="outerHTML"),
            Button("Quarter", cls="segbtn", hx_post="/shell/seg", hx_vals={"seg": "horizon", "val": "Quarter"}, hx_target="#app", hx_swap="outerHTML"),
            cls="seg",
        ), cls="field"),
        Div(Div("Energy", cls="field-label"), Div(
            Button("Low", cls="segbtn", hx_post="/shell/seg", hx_vals={"seg": "energy", "val": "Low"}, hx_target="#app", hx_swap="outerHTML"),
            Button("Mid", cls=f"segbtn{' is-on' if _STATE['energy'] == 'Mid' else ''}", hx_post="/shell/seg", hx_vals={"seg": "energy", "val": "Mid"}, hx_target="#app", hx_swap="outerHTML"),
            Button("High", cls="segbtn", hx_post="/shell/seg", hx_vals={"seg": "energy", "val": "High"}, hx_target="#app", hx_swap="outerHTML"),
            cls="seg",
        ), cls="field"),
        Button("Take it", cls="primary", hx_post="/shell/take", hx_target="#app", hx_swap="outerHTML"),
        Div(Div("Rules in force", cls="field-label"), Div(
            Div("7 commitment slots"),
            Div("One open loop per destination"),
            Div("Every promise carries a dated checkpoint"),
            cls="rules",
        ), cls="field"),
        Div("Local inference · 200 ms", cls="panel-foot"),
        cls="panel",
    )


def _shellgrid():
    return Div(_rail(), _work(), _panel(), cls="shellgrid")


def _statusbar():
    return Div(
        Span("waypoint 0.4"),
        Span(f"{len(_FRAMEWORKS)} frameworks"),
        Span("local · no sync", cls="right"),
        cls="statusbar",
    )


def _shell():
    return Div(_topbar(), _shellgrid(), _statusbar(), cls="app")


@rt("/")
def get():
    return Title("Waypoint — shell for promises"), _shell()


@rt("/shell/cmd")
def post(cmd: str):
    _run(cmd)
    return _shell()


@rt("/shell/view")
def post(view: str):
    _STATE["view"] = view
    _STATE["filter"] = "all"
    return _shell()


@rt("/shell/select")
def post(id: str):
    _STATE["selected"] = id
    return _shell()


@rt("/shell/hold")
def post(id: str):
    p = next((x for x in _STATE["promises"] if x["id"] == id), None)
    if p is not None:
        p["state"] = "Held"
        _STATE["selected"] = id
    return _shell()


@rt("/shell/frame")
def post(frame: str):
    name = next((f[0] for f in _FRAMEWORKS if f[0].lower() == frame.lower()), None)
    if name is not None:
        _cur()["frame"] = name + " → applied"
    return _shell()


@rt("/shell/filter")
def post(filter: str):
    _STATE["filter"] = filter
    return _shell()


@rt("/shell/seg")
def post(seg: str, val: str):
    if seg in ("horizon", "energy"):
        _STATE[seg] = val
    return _shell()


@rt("/shell/take")
def post():
    p = _cur()
    if p["state"] in ("Blocked", "Held"):
        p["state"] = "Active"
    _STATE["out"].append((f"taken {p['id']} — {p['next']} · {_STATE['horizon']} · {_STATE['energy']}", "cmd"))
    return _shell()


def _run(raw: str) -> None:
    s = (raw or "").strip()
    if not s:
        return
    _STATE["out"].append((f"› {s}", "cmd"))
    verb, _, arg = s.partition(" ")
    arg = arg.strip()
    if verb == "help":
        _STATE["out"].append(("help · next · show <view> · hold <id> · frame <name> · clear", ""))
        _STATE["out"].append((f"views: {', '.join(_VIEWS)}", ""))
    elif verb == "next":
        p = _cur()
        _STATE["out"].append((f"  {p['next']} · {p['mins']} min · {p['id']}", "cmd"))
        for w in p["why"]:
            _STATE["out"].append((f"  — {w}", "cmd"))
        _STATE["out"].append((f"  framework: {p['frame']}", "cmd"))
    elif verb == "show":
        if arg in _VIEWS:
            _STATE["view"] = arg
            _STATE["filter"] = "all"
            _STATE["out"].append((f"  {arg} — {_HINTS[arg]}", "cmd"))
        else:
            _STATE["out"].append((f"unknown view {arg} — views: {', '.join(_VIEWS)}", "err"))
    elif verb == "hold":
        p = next((x for x in _STATE["promises"] if x["id"] == arg), None)
        if p is not None:
            p["state"] = "Held"
            _STATE["selected"] = p["id"]
            _STATE["out"].append((f"  {p['id']} held — {p['name']}", "cmd"))
        else:
            _STATE["out"].append((f"unknown record {arg} — try p01 to p05", "err"))
    elif verb == "frame":
        name = next((f[0] for f in _FRAMEWORKS if f[0].lower() == arg.lower()), None)
        if name is not None:
            _cur()["frame"] = name + " → applied"
            _STATE["out"].append((f"  framework → {name}", "cmd"))
        else:
            _STATE["out"].append((f"unknown framework — {', '.join(f[0] for f in _FRAMEWORKS)}", "err"))
    elif verb == "clear":
        _STATE["out"] = []
    else:
        _STATE["out"].append((f"unknown command {verb} — try help", "err"))
