"""Shot-writing helpers shared by the « Pourquoi c'est horrible de naître en … » projects (aout, septembre, juin).
Same conventions as projects/message/direction.py: S() = shot, A() = actor, FR/HEAD/BODY frame a subject in the
vertical 9:16 picture; az = direction towards the camera (90 = in front, +z)."""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from cast_bday import CAST  # noqa: E402


def P(frm, to, look, fov=46, look_to=None, **k):
    c = {"type": "path", "from": [round(v, 2) for v in frm], "to": [round(v, 2) for v in to], "look": [round(v, 2) for v in look], "fov": fov}
    if look_to:
        c["lookTo"] = look_to
    c.update(k)
    return c


def FR(t, W, az=90.0, pitch=6.0, fov=46, ratio=0.6, push=0.07):
    """camera framing a subject of width W centred on t; push = slow dolly-in (negative = pull back)"""
    d = W / (ratio * 2 * math.tan(math.radians(fov / 2)) * 0.5625)
    a, p = math.radians(az), math.radians(pitch)
    v = [-math.cos(p) * math.cos(a), math.sin(p), math.cos(p) * math.sin(a)]
    return P([t[i] + v[i] * d for i in range(3)], [t[i] + v[i] * d * (1 - push) for i in range(3)], list(t), fov)


def hy(sc=1.0, fl=0.0):
    return (3.95 + 0.68) * sc + fl


def HEAD(x, z, sc=1.0, fl=0.0, **k):
    """head-and-shoulders close-up"""
    return FR([x, hy(sc, fl) - 0.35 * sc, z], 3.0 * sc, ratio=k.pop("ratio", 0.62), fov=k.pop("fov", 40), **k)


def BUST(x, z, sc=1.0, fl=0.0, **k):
    """waist-up (the reference's favourite framing)"""
    return FR([x, hy(sc, fl) - 1.3 * sc, z], 4.6 * sc, ratio=k.pop("ratio", 0.66), fov=k.pop("fov", 42), **k)


def BODY(x, z, sc=1.0, fl=0.0, **k):
    """full body"""
    h = 5.6 * sc
    return FR([x, fl + h * 0.5, z], max(3.6 * sc, h * 0.5), ratio=k.pop("ratio", 0.5), **k)


def WIDE(x, y, z, W, **k):
    return FR([x, y, z], W, ratio=k.pop("ratio", 0.95), fov=k.pop("fov", 50), **k)


def A(id, action="idle", **k):
    return dict(id=id, action=action, **k)


def S(env, actors=(), camera=None, **k):
    d = dict(env=env, actors=list(actors), camera=camera or {"type": "medium"})
    d.update(k)
    return d


def sfx(name, at=0, gain=None):
    e = {"name": name, "at": at}
    if gain is not None:
        e["gain"] = gain
    return e


POP = lambda at=0.1: sfx("pop", at, -24)          # noqa: E731
DING = lambda at=0.1: sfx("ding", at, -26)        # noqa: E731
WHOOSH = lambda at=0.0: sfx("whoosh", at, -27)    # noqa: E731
SPARK = lambda at=0.1: sfx("sparkle", at, -27)    # noqa: E731
PHONE = {"type": "path", "from": [0.4, 7.0, 15.5], "to": [0.3, 6.8, 14.0], "look": [0, 6.0, 0], "fov": 50}
INSERT = {"type": "path", "from": [0, 7, 26], "to": [0, 7, 24.5], "look": [0, 7, 0], "fov": 50}


def write(here, sentences, cast_extra=None, max_shot=1.25, defaults=None):
    script = open(os.path.join(here, "input", "script.txt"), encoding="utf-8").read().strip().splitlines()
    if len(script) != len(sentences):
        raise SystemExit(f"{len(sentences)} sentences directed, script has {len(script)} lines")
    cast = {k: json.loads(json.dumps(v)) for k, v in CAST.items()}
    cast.update(cast_extra or {})
    used = {a["id"] for plan in sentences for sh in plan for a in sh.get("actors", [])}
    cast = {k: v for k, v in cast.items() if k in used}
    out = {"cast": cast, "defaults": defaults or {"time": "day"}, "max_shot": max_shot, "sentences": sentences}
    json.dump(out, open(os.path.join(here, "direction.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump(cast, open(os.path.join(here, "cast.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(len(sentences), "sentences,", sum(len(p) for p in sentences), "shots")
