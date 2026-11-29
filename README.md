# DetourCourier

Plans a shortest path through its known map, attempts one move, records newly discovered obstacles and replans. The hidden obstacle list belongs to the simulated environment; planning uses only observed obstacles.

Runs offline with Python 3.12 or 3.13. From this folder:

```sh
python3 agent.py < example.json
python3 -m unittest -v
```

Each observation or move attempt consumes one budget unit. The output includes a decision trace. The process accepts one JSON request and exits; invalid requests produce JSON on stderr and exit code 2.
