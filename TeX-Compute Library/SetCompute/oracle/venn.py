"""Oracle của Venn (fastset). Viết từ định nghĩa toán (luật T11)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, number, split, text  # noqa: E402
from finite import listed  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Venn"
COMMAND = "SetSolveVenn"
FIELDS = ["universe", "union", "neither", "regions", "at-least", "exactly", "min-inter", "max-inter", "min-union", "max-union", "min-neither",
          "max-neither", "steps"]


def whole(s):
    v = number(s)
    bad(v != int(v) or v < 0)
    return int(v)


def atoms(c, k):
    """Số phần tử của từng miền (mặt nạ bit) từ số phần tử của mọi phần giao."""
    full = 1 << k
    return [sum((-1) ** bin(s ^ r).count("1") * c[s] for s in range(1, full) if s & r == r) for r in range(1, full)]


def solve(counts=None, universe=None, exact=None, sets=None):
    known, names, u, n, steps = {}, [], None, None, []
    if sets is not None:
        parts = [listed(x) for x in split(sets)]
        names = "ABC"[:len(parts)]
        bad(len(parts) not in (2, 3))
        if universe is not None:
            if universe.strip()[0] == "{":
                space = listed(universe)
                bad(any(x not in space for p in parts for x in p))
                n = len(space)
            else:
                n = whole(universe)
        for s in range(1, 1 << len(parts)):
            inside = [p for i, p in enumerate(parts) if s >> i & 1]
            known[s] = sum(all(x in p for p in inside) for x in inside[0])
    else:
        n = None if universe is None else whole(universe)
        got = {}
        for item in split(counts):
            name, v = item.rsplit(":", 1)
            mark = "|" if "|" in name else "&"
            key = tuple(x.strip() for x in name.split(mark))
            got[mark if len(key) > 1 else "&", key] = whole(v)
            names += [x for x in key if x != "neither" and x not in names]
        bad(len(names) not in (2, 3))
        for (mark, key), v in got.items():
            if key == ("neither",):
                bad(n is None or u is not None)
                u = n - v
            elif mark == "|":
                bad(len(key) != len(names) or u is not None)
                u = v
            else:
                known[sum(1 << names.index(x) for x in key)] = v
    k = len(names)
    full = 1 << k
    if exact == "true":
        bad(u is not None)
        part = [known.get(r, 0) for r in range(1, full)]
        known = {s: sum(part[r - 1] for r in range(1, full) if r & s == s) for s in range(1, full)}
    name = lambda s: " & ".join(x for i, x in enumerate(names) if s >> i & 1)  # noqa: E731
    rest = [s for s in range(1, full) if s not in known]
    out = dict.fromkeys(FIELDS, NO)
    top = full - 1
    if len(rest) > 1:
        bad(rest != [3, 5, 6, 7] or u is not None)
        one = [known[1], known[2], known[4]]
        low = 0 if n is None else max(0, sum(one) - 2 * n)
        ends = low, min(one), max(one), sum(one) if n is None else min(n, sum(one))
        bad(n is not None and max(one) > n)
        steps = [f"{ends[0]} <= {name(top)} <= {ends[1]}", f"{ends[2]} <= union <= {ends[3]}"]
    else:
        if rest:
            t = rest[0]
            zero, unit = atoms({**known, t: 0}, k), atoms({**known, t: 1}, k)
            lows, highs = [0], [] if n is None else [n]
            lines = [(a, b - a) for a, b in zip(zero, unit)]
            if n is not None or u is not None:
                lines.append(((n if u is None else u) - sum(zero), -(sum(unit) - sum(zero))))
            if u is not None:
                a, b = lines.pop()
                bad(b == 0 or a % b)
                lows, highs = [-a // b], [-a // b]
            for a, b in lines:
                if b:
                    (lows if b > 0 else highs).append(-a // b if b > 0 else a)
                bad(b == 0 and a < 0)
            bad(not highs or max(lows) > min(highs))
            lo, hi = max(lows), min(highs)
            if lo == hi:
                steps.append(f"{name(t)} = {lo}")
                known[t] = lo
        if len(known) < top:
            both = [{**known, t: x} for x in (lo, hi)]
            inter, un = sorted(c[top] for c in both), sorted(sum(atoms(c, k)) for c in both)
            ends = *inter, *un
            steps.append(f"{lo} <= {name(t)} <= {hi}")
        else:
            part = atoms(known, k)
            total = sum(part)
            bad(min(part) < 0 or u not in (None, total) or n is not None and n < total)
            signs = "".join(f" {'+' if bin(s).count('1') % 2 else '-'} {known[s]}" for s in sorted(range(1, full), key=lambda s: (bin(s).count("1"), s)))
            steps.append(f"union = {signs[3:]} = {total}")
            if n is not None:
                steps.append(f"neither = {n} - {total} = {n - total}")
            n = total if n is None else n
            just = [sum(p for r, p in enumerate(part, 1) if bin(r).count("1") == j) for j in range(1, k + 1)]
            out |= {"union": str(total), "neither": str(n - total), "regions": ", ".join(map(str, part)), "exactly": ", ".join(map(str, just)),
                    "at-least": ", ".join(str(sum(just[j:])) for j in range(k))}
            ends = known[top], known[top], total, total
    out |= dict(zip(["min-inter", "max-inter", "min-union", "max-union"], map(str, ends)))
    if n is not None:
        out |= {"universe": str(n), "min-neither": str(n - ends[3]), "max-neither": str(n - ends[2])}
    out["steps"] = ", ".join(steps)
    return out


EDGE = [
    {"counts": "A:10, B:8, A&B:3", "universe": "20"}, {"counts": "A:10, B:8, C:6, A&B:3, A&C:2, B&C:1, A&B&C:1", "universe": "25"}, {"counts": "A:5, B:4, A&B:2"},
    {"counts": "A:15, B:12, A|B:20", "universe": "30"}, {"counts": "A:15, B:12, neither:5", "universe": "30"}, {"counts": "A:15, B:12", "universe": "20"},
    {"counts": "A:15, B:12"}, {"counts": "A:20, B:18, C:15", "universe": "25"}, {"counts": "A:20, B:18, C:15"}, {"counts": "T:20, L:18, H:15, T&L:9, T&H:7, L&H:6, neither:2", "universe": "36"},
    {"counts": "A:20, B:18, C:15, A&B:9, A&C:7, B&C:6", "universe": "40"}, {"counts": "B:12, A&B:5, A|B:20"}, {"counts": "A:7, B:5, A&B:3", "exact": "true", "universe": "18"},
    {"counts": "A:4, B:5, C:6, A&B&C:2", "exact": "true"}, {"counts": "A:3, B:4, A&B:5"}, {"counts": "A:30, B:4", "universe": "20"}, {"counts": "A:3, B:2, A&B:1", "universe": "2"},
    {"counts": "A:3"}, {"counts": "A:3, B:4, A&B:x"}, {"counts": "A:9, B:8, C:7, A&B:3"},
    {"sets": "{1, 2, 3}, {2, 3, 4}"}, {"sets": "{1..6}, {4..9}, {2, 4, 6, 8}", "universe": "{1..12}"}, {"sets": "{a, b}, {b, c}", "universe": "10"}, {"sets": "{1, 2}, {2, 3}", "universe": "{1, 2}"},
]
EXAMPLES = [
    ({"counts": "A:10, B:8, A&B:3", "universe": "20"}, {"union": "15", "neither": "5", "regions": "7, 5, 3", "exactly": "12, 3", "at-least": "15, 3"}),
    ({"counts": "A:15, B:12", "universe": "20"}, {"min-inter": "7", "max-inter": "12", "min-union": "15", "max-union": "20", "regions": "undefined"}),
    ({"counts": "A:15, B:12, A|B:20", "universe": "30"}, {"regions": "8, 5, 7"}),
]


def some(rng):
    k = rng.choice([2, 3])
    part = [rng.randint(0, 9) for _ in range((1 << k) - 1)]
    if rng.random() < .25:
        pick = [", ".join(map(str, sorted(rng.sample(range(1, 10), rng.randint(1, 6))))) for _ in range(k)]
        return {"sets": ", ".join("{%s}" % p for p in pick), "universe": "{1..10}"}
    c = {s: sum(p for r, p in enumerate(part, 1) if r & s == s) for s in range(1, 1 << k)}
    name = lambda s: "&".join(x for i, x in enumerate("ABC") if s >> i & 1)  # noqa: E731
    total, order_ = sum(part), sorted(c, key=lambda s: (bin(s).count("1"), s))
    n = total + rng.randint(0, 8)
    way = rng.random()
    if way < .4:
        return {"counts": ", ".join(f"{name(s)}:{c[s]}" for s in order_), "universe": str(n)}
    if way < .7:
        return {"counts": ", ".join([*(f"{name(s)}:{c[s]}" for s in order_[:-1]), *([f"{'|'.join('ABC'[:k])}:{total}"] if way < .55 else [])]), "universe": str(n)}
    return {"counts": ", ".join(f"{name(s)}:{c[s]}" for s in order_[:k]), "universe": str(n)}


cases = make_cases(EDGE, some, 80)

if __name__ == "__main__":
    cli(sys.modules[__name__])
