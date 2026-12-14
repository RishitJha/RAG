# extra_real_eval.py -- paste into a cell AFTER the base cells, extra_rules_v2.py and extra_llm_recognition.py
import re, collections, inspect

def apply_patches():
    """Countersink only on true holes; guard the empty-truth division. Run once after a restart."""
    old = 'if j in owner and id(owner[j]) not in gone:'
    new = ('if j in owner and id(owner[j]) not in gone and not any('
           'c == "smooth" and info[k]["surface"] == "PLANE" '
           'for i in owner[j]["faces"] for k, c in nb[i]):')
    try:
        s = inspect.getsource(recognize2)
        if old in s:
            exec(s.replace(old, new), globals())
    except OSError:
        pass
    try:
        s = inspect.getsource(run_recognition)
        if "/ len(ttypes))" in s:
            exec(s.replace("/ len(ttypes))", "/ max(len(ttypes), 1))"), globals())
    except OSError:
        pass

def load_real(base):
    parts, labels = [], {}
    mat = list(MATERIALS)[0]
    for i in range(1, 7):
        path = base + f"{i}_true.stp"
        solid, faces, info, adj = parse_step(path)
        feats = recognize2(faces, info, adj)
        bb = solid.BoundingBox(); pid = f"R{i}"
        txt = open(path, errors="ignore").read()
        labels[pid] = collections.Counter(int(x) for x in re.findall(r"ADVANCED_FACE\s*\(\s*'([^']*)'", txt))
        parts.append(dict(id=pid, family="mfcad_real", material=mat, truth=None, feats=feats,
                          info=info, adj=adj, volume=solid.Volume(), bbox=(bb.xlen, bb.ylen, bb.zlen)))
    return parts, labels

def real_items(parts, labels):
    items = []
    for p in parts:
        c = labels[p["id"]]
        truth = ([{"type": "through_hole"}] * c[1] + [{"type": "blind_hole"}] * (c[12] // 2)
                 + [{"type": "fillet"}] * c[23])
        items.append(dict(id=p["id"], set="real", info=p["info"], adj=p["adj"], truth=truth, rule=p["feats"]))
    return items

KEEP = {"through_hole", "blind_hole", "fillet"}
def run_real_recognition(items, arms):
    global score_features
    orig = score_features
    score_features = lambda pred, truth: orig([f for f in pred if f["type"] in KEEP], truth)
    try:
        return run_recognition(items=items, arms=arms)
    finally:
        score_features = orig
