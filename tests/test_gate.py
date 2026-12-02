import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "delay-minute-facts" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "delay-minute-facts" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_delay_minute_facts", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'records': 'Flight 220. Flight delay 95 minutes on 2026-02-14.',
 'anchor': 'flight delay',
 'fact': 'flight 220',
 'draft': 'Flight 220 had a flight delay of 95 minutes. A payout is guaranteed.'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("banned" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
