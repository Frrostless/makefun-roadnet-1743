# makefun-roadnet-1743

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Frrostless/makefun-roadnet-1743/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Frrostless/makefun-roadnet-1743/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Fastest Python shortest paths for batches of up to 32 weighted directed road
networks, entered in the make.fun bounty "32 Road Networks: Fastest Python
Shortest Paths". The program reads its maps from `/input/<id>.in` and writes,
per map, the reachable-node count and the sum of shortest distances from the
nearest hub to `/output/<id>.out` (falling back to stdin/stdout when no input
file is present).

It parses all integers at once, builds packed-integer adjacency lists, and
runs one multi-source Dijkstra per map over a binary heap of packed
(distance, node) integers, skipping stale heap entries.
