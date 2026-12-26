"""Energy between visible updates, using full request bounds for the edges."""
import csv
import math
from pathlib import Path

with Path(__file__).with_name("meter.csv").open(newline="") as f:
    rows = csv.reader(f)
    if next(rows) != ["start_s", "end_s", "watts", "relative_wh"]:
        raise ValueError("columns")
    data = [tuple(map(float, row)) for row in rows]
if len(data) != 271 or any(len(r)!=4 or not all(map(math.isfinite,r)) for r in data):
    raise ValueError("coverage")
a,b,w,e = zip(*data)
if a[0] or e[0] or min(w)<0 or any(x>y for x,y in zip(a,b)):
    raise ValueError("invalid request")
if any(b[i-1]>=a[i] or e[i]<e[i-1] for i in range(1,len(data))):
    raise ValueError("overlap or counter regression")
edges = [i for i in range(1,len(e)) if e[i]>e[i-1]]
if len(edges)<2:
    raise ValueError("insufficient updates")
for i in edges:
    print(f"Update in [{a[i-1]:.6f}, {b[i]:.6f}] s, +{e[i]-e[i-1]:.3f} Wh")
i,j = edges[0],edges[-1]
shortest,longest = a[j-1]-b[i], b[j]-a[i-1]
if shortest<=0:
    raise ValueError("overlapping brackets")
t = [(x+y)/2 for x,y in zip(a,b)]
display = math.fsum((w[k]+w[k-1])*(t[k]-t[k-1])/2 for k in range(1,len(t)))/(t[-1]-t[0])
delta = e[j]-e[i]
print(f"All samples, midpoint span {t[-1]-t[0]:.4f} s, display {display:.4f} W, counter {3600*e[-1]/(t[-1]-t[0]):.4f} W")
print(f"Between updates {delta:.3f} Wh, {shortest:.4f} to {longest:.4f} s")
print(f"Timing-only range {3600*delta/longest:.4f} to {3600*delta/shortest:.4f} W")
