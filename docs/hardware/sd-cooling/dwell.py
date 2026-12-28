"""One SD dwell. Relative elapsed seconds, displayed watts, relative Wh."""
import csv
import math
import statistics
from pathlib import Path


def analyze(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        reader = csv.reader(src)
        if next(reader) != ["seconds", "watts", "wh"]:
            raise ValueError("unexpected columns")
        data = [tuple(map(float, row)) for row in reader]
    if len(data) != 254 or any(len(r) != 3 or not all(map(math.isfinite, r)) for r in data):
        raise ValueError("incomplete readings")
    t, p, e = zip(*data)
    dt = [b-a for a, b in zip(t, t[1:])]
    de = [b-a for a, b in zip(e, e[1:])]
    if (t[0] != 0 or e[0] != 0 or t[-1] < 1260 or e[-1] < 2.4 or
            min(dt) <= 0 or max(dt) > 10 or min(de) < 0 or min(p) < 0):
        raise ValueError("invalid dwell, gap or counter reset")
    def average(i, j):
        return math.fsum((p[k]+p[k+1])*dt[k]/2 for k in range(i,j))/(t[j]-t[i])
    mean = average(0, len(t)-1)
    counter = e[-1]*3600/t[-1]
    edges = [i+1 for i,x in enumerate(de) if x > 0]
    if len(edges)<2:
        raise ValueError("insufficient energy updates")
    first, last = edges[0], edges[-1]
    # If each transition occurred between its previous and current read,
    # the two intervals bound the span of complete meter increments.
    # This sensitivity excludes calibration and unmeasured reporting lag.
    energy = e[last]-e[first]
    shortest, longest = t[last-1]-t[first], t[last]-t[first-1]
    if shortest <= 0:
        raise ValueError("unresolved transition spacing")
    print(f"{len(t)} reads, {t[-1]:.3f} s, largest gap {max(dt):.3f} s")
    print(f"Displayed range {min(p):.3f} to {max(p):.3f} W, median {statistics.median(p):.3f} W")
    print(f"Time-weighted {mean:.4f} W, integrated {mean*t[-1]/3600:.4f} Wh")
    print(f"First and last ~5 minutes {average(0,60):.4f} and {average(len(t)-61,len(t)-1):.4f} W")
    print(f"Counter {e[-1]:.4f} Wh, {counter:.4f} W, {len(edges)} updates")
    print(f"Positive steps {min(x for x in de if x>0):.4f} to {max(de):.4f} Wh")
    print(f"One largest step over full window {max(de)*3600/t[-1]:.4f} W")
    print(f"Complete increments {energy:.4f} Wh, sampling-only sensitivity {energy*3600/longest:.4f} to {energy*3600/shortest:.4f} W")
    print(f"Displayed mean minus 15 W {mean-15:+.4f} W, minus 7 W {mean-7:+.4f} W")


if __name__ == "__main__":
    analyze(Path(__file__).with_name("dwell.csv"))
