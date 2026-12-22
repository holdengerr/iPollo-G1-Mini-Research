# What can the G22 use as a clock?

The mapped code in four stock images contains **no direct standard counter CSR access**. Two physical runs recorded Timer3 service at about two events per second. Even a constant-period model that fits both runs permits more than 2 ms of accumulated error over one minute. A firmware clock for short deadlines still needs separate qualification.

## Timing from two physical runs

The [December 4 v7 experiments](sustained-custom-rescue-results.md) used a custom runtime with an early stock-compatible prefix. The MCU reported a cumulative count of accepted Timer3 services. These reports include the effects of foreground polling and a minimum service gap. The [earlier control experiment](timer3-control-retention.md) describes the underlying service sequence.

For the rescue run, 263 of 263 saved reads decoded as timer markers. For the late-proof run, 121 of 125 decoded. In each run the first and last decoded counts were 2 and 1080. Linux monotonic time between the two read completions was 539.000161 and 538.995800 seconds respectively.

I selected adjacent decoded reads with unchanged generation and completion times 220–280 ms apart. Of 343 such pairs, 169 showed no increment and 174 showed one. For a single increment to count *n*, the previous read start and current read completion bound the publication time *t(n)* if each read coherently returned the then-current marker. This assumes no missed wrap, restart or change of counter identity.

The [derived intervals](timer3-brackets.csv) contain only the run label, new count and those two bounds. Times are in nanoseconds relative to the first retained lower bound in each run. The original device logs stay private.

### Which constant periods fit?

Assume a fixed period *P* and one unknown offset per run. For every pair of count intervals *i < j*, require

    (lower[j] - upper[i]) / (j - i) <= P <= (upper[j] - lower[i]) / (j - i)

Intersect these limits over all pairs. At a given period, this is equivalent to requiring a common offset for every interval in that run. Reproduce the results with `python3 docs/reverse-engineering/timer3_bounds.py` from the repository root. The script uses exact fractions before display rounding.

| Run | Intervals | Minimum P (ms) | Maximum P (ms) | Counts setting the lower and upper limits |
|---|---:|---:|---:|---|
| Rescue | 124 | 499.908838 | 500.026915 | 173–861 and 216–1037 |
| Late proof | 50 | 499.986553 | 500.084681 | 113–795 and 98–113 |

If the same period applies to both, the intersection is 499.986553–500.026915 ms. Over 120 spacings, the signed difference from 60 seconds can range from −1.614 to +3.230 ms. Exactly 500 ms fits too. These are feasible values under the model. They provide neither a confidence interval nor a measurement of actual drift. Variable service latency could produce other behavior. The data cannot certify individual 50 ms intervals or a 2 ms skew limit. Do not transfer this fit to a different runtime or infer the oscillator frequency from it.

## Search for an existing counter reader

The [checker](check_clock_csrs.py) verifies the full SHA-256 of each local file before reporting. It inspects every halfword-aligned four-byte window in the mapped little-endian code ranges, including overlapping windows. This covers a 32-bit instruction following a compressed instruction. A match can also occur in unreachable data or across instruction boundaries.

| File | File code range, end excluded | Windows | Possible CSR instructions |
|---|---|---:|---:|
| Mini-G22.bin | 0xd000–0x14e10 | 16,135 | 33 |
| Mini-G22-Loader.bin | 0–0xec4 | 1,889 | 23 |
| G22.bin | 0xd000–0x15190 | 16,583 | 33 |
| G22-Loader.bin | 0–0x1020 | 2,063 | 23 |
| Optional local 2100 image | 0xd000–0x14e10 | 16,135 | 33 |

Use Python 3 with local copies of the four stock files. Replace the example input directory as needed.

```sh
python3 docs/reverse-engineering/check_clock_csrs.py \
  --mini-app inputs/Mini-G22.bin --mini-loader inputs/Mini-G22-Loader.bin \
  --full-app inputs/G22.bin --full-loader inputs/G22-Loader.bin
```

The stock inputs give 36,670 windows and 112 matches. Adding `--local-2100 inputs/Mini-G22-2100-1480-1060.bin` for the exact pinned variant gives 52,805 windows and 145 matches. Only CSR addresses 0x300, 0x304, 0x305, 0x341, 0x342, 0x7c4, 0x7c5 and 0x8ff occur. All four 32-entry ranges beginning at 0xb00, 0xb80, 0xc00 and 0xc80 have zero matches.

The check uses the six [RISC-V CSR instruction encodings](https://docs.riscv.org/reference/isa/v20260120/unpriv/rv-32-64g.html), the [counter extensions](https://docs.riscv.org/reference/isa/v20260120/unpriv/counters.html) and the [machine counter registers](https://docs.riscv.org/reference/isa/v20240411/priv/machine.html). It cannot determine whether the silicon implements a particular CSR, a memory-mapped timer or a separate oscillator. A useful next measurement needs a documented read source, a known time domain and an independent reference observed across load and stop transitions.
