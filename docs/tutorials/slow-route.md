# Find where a route gets slow

Use `mtr` to see loss and latency at every hop.

## Run mtr

`mtr` sends one probe to each hop in every round. `-c` sets the rounds and `-n` skips reverse DNS.

```bash
icmpx mtr 1.1.1.1 -c 20 -n
```

A route with a problem, with documentation addresses:

```text
    Host            Loss  Sent   Last    Avg   Best  Worst  StDev
 1  192.0.2.1         0%    20    1.4    1.4    1.3    1.5    0.0
 2  192.0.2.254       0%    20    3.6   19.7    3.6   32.3    9.3
 3  198.51.100.5      0%    20    4.4    4.3    4.0    4.6    0.2
 4  198.51.100.17     0%    20   41.6   41.4   39.1   43.7    1.3
 5  203.0.113.10      0%    20   39.4   42.0   39.1   44.8    2.0
```

## Read the table

Look for a rise that stays. Hop 4 adds about 37 ms and the target keeps it: the delay starts between
hops 3 and 4.

A rise that shows at one hop only is different. Hop 2 is slow on average, but hop 3 is fast again:
that router is slow to answer the probe itself, not to forward your packets. Loss follows the same rule.

## The same in Python

`traceroute` with more probes per hop gives the replies to build the same view.

```python
from icmpx import Client, Stats

with Client() as client:
    hops = client.traceroute("1.1.1.1", probes=5)

previous = 0.0
for hop in hops:
    stats = Stats()
    for reply in hop.replies:
        stats = stats.add(reply)
    if stats.avg is None:
        print(f"{hop.ttl:>2}  *")
        continue
    step = stats.avg - previous
    previous = stats.avg
    print(f"{hop.ttl:>2}  {hop.addr:<15}  {stats.avg:7.2f} ms  {step:+7.2f} ms  {stats.loss:.0f}% loss")
```
