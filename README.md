# DetourCourier

A courier plans a shortest route across a grid. Partway through the trip it discovers that a square on its route is blocked. DetourCourier shows the next decision after that discovery, including the move that cost time without changing the courier’s position.

## Run the example

From the repository root, using Python 3.12 or 3.13 and its standard library:

```sh
python3 agent.py < example.json
```

The [sample map](example.json) has the goal three squares to the right of the start and a second row available for a detour.

| Attempt | Result | Cell (row, column) |
| --- | --- | --- |
| 1 | Move right | `[0, 1]` |
| 2 | Discover a blocked square and stay in place | `[0, 2]` |
| 3–6 | Move down, right, right and up | `[1, 1]` → `[1, 2]` → `[1, 3]` → `[0, 3]` |

The result is `arrived` after six attempts. Set the example’s budget to two to see a trace that stops immediately after the discovery.

## Build a map

- `grid` is a rectangular array of strings, up to 50 rows by 50 columns. Use one `S` for the start, one `G` for the goal, `.` for open cells and `#` for known walls.
- `blocked` is an optional list of zero-based `[row, column]` pairs on open cells. The simulated environment uses it to judge attempted moves. The planner learns about each hidden obstacle on contact.
- `budget` is an integer from 0 to 1,000. A successful move and a blocked attempt each cost one unit.

At each turn, [the planner](agent.py) runs breadth-first search on its current map and tries the first step on a shortest path. It explores right, down, left and up in that order. The JSON response contains a `trace` and a `status` of `arrived`, `budget` (out of attempts), or `unreachable` (the current map has no route).

## Check the behavior

```sh
python3 -m unittest -v
```

The [tests](test_agent.py) cover detours, unreachable goals, budget exhaustion, repeatable traces and the command-line interface. The CLI accepts one JSON request of up to 64 KiB on standard input. Invalid input produces a JSON error on standard error and exit code 2.

---

## Architecture & Repository Map

```mermaid
flowchart TD
    root["DetourCourier"]
    root --> n0["agent.py: Agent implementation"]
    root --> n1["example.json: Structured JSON data / confi"]
    root --> n2["test_agent.py: Automated test module"]
    root --> tests["Tests & Verification"]
```
