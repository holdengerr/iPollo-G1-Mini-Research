"""Elapsed publication rates. Exclude carry-in and first observed change."""
from pathlib import Path


def rates(rows):
    *series, summary = rows
    if not summary.startswith("S "):
        raise ValueError("missing completion")
    polls, count, elapsed, peak, oldest, cpu = map(int,summary.split()[1:])
    if count != len(series) or count<4 or elapsed<60_000_000_000 or oldest>=4000:
        raise ValueError("invalid summary")
    data=[]
    for line in series:
        tag, lo, hi, epoch, *raw=line.split()
        lo,hi,epoch=int(lo),int(hi),int(epoch)
        pulses=list(map(int,raw))
        if tag!="P" or len(raw)!=4 or min(pulses)<161 or max(pulses)>500 or hi<=lo:
            raise ValueError("invalid pulse record")
        if data and (not lo or lo<data[-1][1] or epoch<=data[-1][2]):
            raise ValueError("nonmonotonic or overlapping publications")
        data.append((lo,hi,epoch,pulses))
    if data[0][0]!=0:
        raise ValueError("missing carry-in")
    observed=data[1:]
    gaps=[(b[1]-a[0])/1e9 for a,b in zip(observed,observed[1:])]
    if max(gaps)>=2:
        raise ValueError("cadence unresolved")
    low=(observed[-1][0]-observed[0][1])/1e9
    high=(observed[-1][1]-observed[0][0])/1e9
    n=len(observed)-1
    mid=(low+high)/2
    print(f"{polls} polls, {count} rows, {elapsed/1e9:.6f} s, observer CPU {cpu/1000:.3f} ms")
    print(f"Peak poll {peak/1e6:.3f} ms, oldest acquisition floor age at poll {oldest} ms")
    print(f"{n} intervals, {low:.6f} to {high:.6f} s, max gap upper bound {max(gaps):.4f} s")
    print(f"Mean publication period {low/n:.6f} to {high/n:.6f} s")
    print("channel rises lower_Hz midpoint_Hz upper_Hz legacy_display")
    for channel in range(4):
        total=sum(r[3][channel] for r in observed[1:])
        print(channel+1,total,*(f"{total/t:.3f}" for t in (high,mid,low)),f"{25*total/n:.2f}")

if __name__=="__main__":
    rates(Path(__file__).with_name("rows.txt").read_text(encoding="utf-8-sig").splitlines())
