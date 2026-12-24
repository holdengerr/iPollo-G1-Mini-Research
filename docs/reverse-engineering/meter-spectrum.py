"""Compare 180-second meter records using nominal half-second spacing."""
from pathlib import Path
from cmath import exp, pi
import csv


def measure(path):
    with path.open() as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 361:
        raise ValueError("expected 361 readings")
    t = [float(r["midpoint_s"]) for r in rows]
    w = [float(r["watts"]) for r in rows]
    print(path.stem, "max schedule error s", round(max(abs(s-i/2) for i,s in enumerate(t)),4))
    # Exclude closing endpoint so each cycle contributes once.
    from statistics import mean
    for stride in (2,4,8,10,12,24):
        means = [mean(w[i:360:stride]) for i in range(stride)]
        print("spacing s, min/max W", stride/2, round(min(means),2), round(max(means),2))
    for mode in ("floor", "raw", "drop"):
        selected = [(i,max(99,v) if mode=="floor" else v) for i,v in enumerate(w[:-1])
                    if mode != "drop" or v >= 99]
        avg = sum(v for _,v in selected)/len(selected)
        for actual in (False,True):
            def amplitude(k):
                return 2*abs(sum((v-avg)*exp(2j*pi*k*(t[i] if actual else i/2)/180)
                                 for i,v in selected))/len(selected)
            peak = max(range(2,85),key=amplitude)
            print(mode, "midpoints" if actual else "nominal", peak, round(180/peak,3),
                  round(amplitude(peak),3), round(amplitude(15),3))


if __name__ == "__main__":
    for number in (21,32):
        measure(Path(__file__).with_name(f"meter-m{number}.csv"))
