import json
import subprocess
import sys
import unittest
from pathlib import Path
from agent import solve

class AgentTests(unittest.TestCase):
    job=json.loads(Path(__file__).with_name("example.json").read_text())
    def test_detour(self):
        out=solve(self.job)
        self.assertEqual(out["status"],"arrived")
        self.assertEqual([x["action"] for x in out["trace"]].count("blocked"),1)
        self.assertEqual(out["trace"][-1]["cell"],[0,3])
    def test_unreachable(self):
        self.assertEqual(solve(dict(grid=["S.G"],blocked=[[0,1]],budget=5))["status"],"unreachable")
    def test_budget(self):
        self.assertEqual(solve(dict(self.job,budget=1))["status"],"budget")
    def test_bad_obstacle(self):
        with self.assertRaises(ValueError): solve(dict(self.job,blocked=[[0,0]]))

    def test_invalid_budget(self):
        for n in [-1,True,1001,"3"]:
            with self.assertRaises(ValueError): solve(dict(self.job,budget=n))
    def test_repeatable(self):
        self.assertEqual(solve(self.job),solve(self.job))
    def cli(self,data):
        return subprocess.run([sys.executable,str(Path(__file__).with_name("agent.py"))],input=data,capture_output=True,text=True)
    def test_cli(self):
        result=self.cli(json.dumps(self.job))
        self.assertEqual(result.returncode,0)
        self.assertEqual(json.loads(result.stdout),solve(self.job))
    def test_cli_errors(self):
        for data in ["{","[]"," "*65537]:
            result=self.cli(data)
            self.assertEqual(result.returncode,2)
            self.assertIn("error",json.loads(result.stderr))
