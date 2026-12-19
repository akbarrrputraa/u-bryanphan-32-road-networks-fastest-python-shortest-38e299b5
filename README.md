# u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/akbarrrputraa/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/akbarrrputraa/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Fast multi-source shortest paths over up to 32 directed road networks: the input is parsed as a JSON integer array through CPython's C scanner, roads are packed into single integers, and each map is solved with Dial's bucket algorithm when road lengths are tiny or a packed-entry binary heap otherwise. For each map it writes the reachable-node count and the sum of shortest distances from the hubs.

Bounty: https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5

## Run it

```sh
python3 -P -s main.py
```

It reads the single test file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes the matching answer file to `/output` (or `$MAKEFUN_OUTPUT_DIR`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=zm2jvf0q&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
