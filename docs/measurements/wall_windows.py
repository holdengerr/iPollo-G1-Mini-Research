"""Reproduce the M21 wall meter window analysis using only relative readings."""
from pathlib import Path
from statistics import median
import csv


def decode(lines):
    rows = list(csv.reader(lines))[1:]
    stamp, energy, power = zip(*(list(map(int,row)) for row in rows))
    if len(rows)!=361 or any(a>=b for a,b in zip(stamp,stamp[1:])):
        raise ValueError("incomplete trace")
    return [v/2e9 for v in stamp],[v/1000 for v in energy],[v/10 for v in power]


def screen(t,wh,watts):
    edges = [i for i in range(1,len(t)) if wh[i]>wh[i-1]]
    steps = [wh[i]-wh[i-1] for i in edges]
    cumulative = [0.]
    for i in range(1,len(t)):
        cumulative.append(cumulative[-1]+(watts[i]+watts[i-1])*(t[i]-t[i-1])/7200)
    print("Reads, counter steps, span s, Wh",len(t),len(edges),
          round(t[-1],3),round(wh[-1],3))
    print("Observed step Wh range",round(min(steps),3),round(max(steps),3))
    for width in [6,15,30,60,90,120,180]:
        delta = 2*width
        pairs = [(i,i+delta) for i in range(len(t)-delta)]
        def power(series):
            return [(series[b]-series[a])*3600/(t[b]-t[a]) for a,b in pairs]
        counter, integral = power(wh),power(cumulative)
        diff = [abs(x-y) for x,y in zip(counter,integral)]
        print(width,len(pairs),*[round(x,3) for x in
              (min(counter),max(counter),min(integral),max(integral),median(diff),max(diff))])
    # Attribute each displayed low once to a complete observed counter interval.
    for shift in [-2,0,2]:
        bins = {True:[],False:[]}
        for a,b in zip(edges,edges[1:]):
            if a+shift<0 or b+shift>=len(t):
                continue
            low = min(watts[a+shift+1:b+shift+1])<80
            bins[low].append(t[b]-t[a])
        for low,span in bins.items():
            print("offset reads",shift,"low",low,"n",len(span),"min median max s",
                  *[round(x,3) for x in (min(span),median(span),max(span))])
    # Conditional design sensitivity, NOT a meter specification.
    for power_w in [7,15,100]:
        print("W, seconds per largest observed step, seconds for step <=5% of energy",
              power_w,round(max(steps)*3600/power_w,2),round(max(steps)*72000/power_w,2))


if __name__=="__main__":
    screen(*decode(Path(__file__).with_name("wall_m21.csv").read_text().splitlines()))
