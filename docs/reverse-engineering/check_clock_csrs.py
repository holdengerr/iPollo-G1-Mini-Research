"""Count possible RV32 CSR instructions in pinned G22 code spans.

Scan every halfword boundary, including overlaps, so compressed instructions
cannot hide a following 32-bit instruction. Hits need not be reachable code.
This scan cannot establish silicon capabilities or detect memory-mapped timers.
"""

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
from struct import unpack_from


# File offsets [start, end) and SHA-256 of the complete original file.
IMAGES = {
    "mini-app": (0xD000, 0x14E10, "4c8a4e27dae159fbb9785dc711ec4f823d4b74d68a43844e39fc6bce5032d3b1"),
    "mini-loader": (0, 0xEC4, "edfd117fc98657d869a1ef9c44c7657d7677cbc1baa6ec41653179c835a55ab1"),
    "full-app": (0xD000, 0x15190, "875aa06935db04aee2bcfc08349a84a9fe56de94a36ad92e1a8d4abe7518db66"),
    "full-loader": (0, 0x1020, "3196a34935426e2fcb1b56356d0b93d70367686be01a4c5108f029ee0b8297ba"),
    "local-2100": (0xD000, 0x14E10, "6ac8f005878f84bc68f6e17f19d60e1f840aad8033802ae61cce67686505431d"),
}


def scan(role, path):
    start, end, digest = IMAGES[role]
    try:
        data = path.read_bytes()
    except OSError:
        raise SystemExit(f"{role} unreadable") from None
    if sha256(data).hexdigest() != digest or end > len(data):
        raise SystemExit(f"{role} image mismatch")
    positions = range(start, end - 3, 2)
    counts = Counter()
    for pos in positions:
        word, = unpack_from("<I", data, pos)
        if (word & 0x7F) == 0x73 and ((word >> 12) & 7) in (1, 2, 3, 5, 6, 7):
            counts[word >> 20] += 1
    return len(positions), counts


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    for role in IMAGES:
        parser.add_argument("--" + role, dest=role, type=Path, metavar="FILE",
                            required=role != "local-2100")
    args = vars(parser.parse_args())
    results = {role: scan(role, path) for role, path in args.items() if path is not None}
    total = Counter()
    tested = 0
    for role, (positions, counts) in results.items():
        start, end, _ = IMAGES[role]
        tested += positions
        total.update(counts)
        csrs = " ".join(f"{csr:#05x}={counts[csr]}" for csr in sorted(counts))
        print(f"{role} [{start:#x},{end:#x}) positions={positions} hits={sum(counts.values())} {csrs}")
    print(f"images={len(results)} positions={tested} hits={sum(total.values())}")
    for base in (0xB00, 0xB80, 0xC00, 0xC80):
        print(f"[{base:#x},{base+32:#x}) hits={sum(total[i] for i in range(base, base+32))}")


if __name__ == "__main__":
    main()
