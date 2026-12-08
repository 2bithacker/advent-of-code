#!/usr/bin/env python3

import fileinput
from collections import defaultdict

if __name__ == "__main__":
    offsets = defaultdict(list)
    mids = defaultdict(list)
    ends = defaultdict(list)
    known = dict()

    for raw_line in fileinput.input(encoding="utf-8"):
        line = raw_line.strip()
        t = line.split()

        if t[2] == "at":
            # A is at x,y
            (x, y) = map(int, t[3].split(","))
            known[t[0]] = (int(x), int(y))

        elif t[3] == "from":
            # A is x,y from B
            (x, y) = map(int, t[2].split(","))
            offsets[t[0]].append((x, y, t[4]))
            offsets[t[4]].append((-x, -y, t[0]))

        elif t[2] == "between":
            # A is between B and C
            mids[t[0]].append((t[3], t[5]))
            ends[t[3]].append((t[0], t[5]))
            ends[t[5]].append((t[0], t[3]))

    loops = 0
    solved = 1
    while solved > 0:
        solved = 0
        loops += 1

        # simple offsets from known points
        for x in offsets:
            if x in known:
                continue
            for dx, dy, z in offsets[x]:
                if z not in known:
                    continue
                known[x] = (known[z][0] + dx, known[z][1] + dy)
                solved += 1

        # midpoints of lines with known ends
        for b in mids:
            if b in known:
                continue
            for a, c in mids[b]:
                if a not in known or c not in known:
                    continue
                ax, ay = known[a]
                cx, cy = known[c]
                known[b] = ((ax + cx) // 2, (ay + cy) // 2)
                solved += 1

        # endpoints of lines with known mids + other ends
        for a in ends:
            if a in known:
                continue
            for b, c in ends[a]:
                if b not in known or c not in known:
                    continue
                bx, by = known[b]
                cx, cy = known[c]
                dx = cx - bx
                dy = cy - by
                known[a] = (bx - dx, by - dy)
                solved += 1

        # parallelograms
        for b1 in mids:
            if b1 not in known:
                continue
            for a1, c1 in mids[b1]:
                for dx1, dy1, a1_z in offsets[a1]:
                    for dx2, dy2, c1_z in offsets[c1]:
                        if dx1 != dx2 or dy1 != dy2:
                            continue
                        for b2, c2 in ends[a1_z]:
                            if c2 != c1_z:
                                continue
                            if b2 in known:
                                continue
                            x, y = known[b1]
                            known[b2] = (x - dx1, y - dy1)
                            solved += 1

        # midpoints with shared ends
        for a in ends:
            for b1, c1 in ends[a]:
                for b2, c2 in ends[a]:
                    if c1 != c2:
                        continue
                    if b1 == b2:
                        continue
                    if b1 not in known or b2 in known:
                        continue
                    known[b2] = known[b1]
                    solved += 1

        # ends with shared midpoints
        for a in ends:
            for b1, c1 in ends[a]:
                for b2, c2 in ends[a]:
                    if b1 != b2:
                        continue
                    if c1 == c2:
                        continue
                    if c1 not in known or c2 in known:
                        continue
                    known[c2] = known[c1]
                    solved += 1

        print(f"Solved {solved} this loop.")
    print(f"Solved {len(known)} in {loops} loops.\n")

    if "SHOVEL" in known:
        print(f"SHOVEL is at {known['SHOVEL'][0]},{known['SHOVEL'][1]}")
    if "X" in known:
        print(f"X is at {known['X'][0]},{known['X'][1]}")
