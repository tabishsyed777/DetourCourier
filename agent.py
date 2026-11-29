import json
import sys

def budget(job):
    limit = job.get("budget")
    if type(limit) is not int or not 0 <= limit <= 1000:
        raise ValueError("Budget must be an integer from 0 to 1000")
    return limit

def solve(job):
    if not isinstance(job, dict):
        raise ValueError("Expected a JSON object")
    budget(job)
    return run(job)

def run(job):
    from collections import deque
    grid = job.get("grid")
    if not isinstance(grid,list) or not 1 <= len(grid) <= 50 or not all(isinstance(r,str) for r in grid):
        raise ValueError("Expected a map of up to 50 rows")
    width=len(grid[0])
    if not 1 <= width <= 50 or any(len(r)!=width or set(r)-set(".#SG") for r in grid):
        raise ValueError("Invalid map width or symbols")
    cells={(i,j):v for i,r in enumerate(grid) for j,v in enumerate(r)}
    if list(cells.values()).count("S")!=1 or list(cells.values()).count("G")!=1:
        raise ValueError("Map needs one start and one goal")
    hidden=job.get("blocked",[])
    if not isinstance(hidden,list) or any(not isinstance(p,list) or len(p)!=2 or any(type(n)!=int for n in p) or cells.get(tuple(p))!="." for p in hidden):
        raise ValueError("Hidden obstacles must occupy open cells")
    obstacles=set(map(tuple,hidden))
    position=next(p for p,v in cells.items() if v=="S")
    goal=next(p for p,v in cells.items() if v=="G")
    allowed={p for p,v in cells.items() if v!="#"}
    trace=[]
    while position!=goal and len(trace)<budget(job):
        queue=deque([position])
        parent={position:None}
        while queue and goal not in parent:
            row,col=queue.popleft()
            for step in [(row,col+1),(row+1,col),(row,col-1),(row-1,col)]:
                if step in allowed and step not in parent:
                    parent[step]=(row,col)
                    queue.append(step)
        if goal not in parent:
            return {"status":"unreachable","trace":trace}
        step=goal
        while parent[step]!=position:
            step=parent[step]
        if step in obstacles:
            allowed.remove(step)
            action="blocked"
        else:
            position=step
            action="move"
        trace.append({"action":action,"cell":list(step)})
    return {"status":"arrived" if position==goal else "budget","trace":trace}

if __name__ == "__main__":
    try:
        raw=sys.stdin.buffer.read(65537)
        if len(raw)>65536:
            raise ValueError("Request exceeds 64 KiB")
        print(json.dumps(solve(json.loads(raw))))
    except (ValueError,RecursionError) as exc:
        print(json.dumps({"error":str(exc)}),file=sys.stderr)
        sys.exit(2)
