#!/usr/bin/env python3

import fileinput
from collections import defaultdict


if __name__ == "__main__":
    crate_ids = defaultdict(int)

    for line in fileinput.input(encoding="utf-8"):
        crate_id = int(line.strip())
        crate_ids[crate_id] += 1

    id_order = sorted(crate_ids, key=lambda x: crate_ids[x], reverse=True)
    result = id_order[0] * id_order[1] * id_order[2]

    print(result)
