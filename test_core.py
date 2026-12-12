# Created and owned by Shoukhin.
import unittest,tempfile,json,threading
from pathlib import Path
from unittest.mock import patch
import core
P=Path(__file__).parent
class Tests(unittest.TestCase):
    def setUp(self):self.src=core.FixtureSource(P/"example-fixture.json",core.PATHS)
    def test_summary_1(self):self.assertEqual(core.version(self.src)["version"],"demo")
    def test_summary_2(self):self.assertEqual(core.pools(self.src)["pool_count"],2)
    def test_summary_3(self):self.assertEqual(core.pools(self.src)["unhealthy_count"],1)
    def test_summary_4(self):self.assertNotIn("hostname",core.version(self.src))
    def test_bad_response(self):self.src.data[core.PATHS[1]]={"bad":"data"};self.assertRaises(ValueError,core.pools,self.src)
    def test_unknown_method(self):
        with self.assertRaises(ValueError):self.src.get("not-allowed")
    def test_bad_fixture(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"data.json";p.write_text("{}")
            with self.assertRaises(ValueError):core.FixtureSource(p,core.PATHS)
    def test_midclt_policy(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"midclt";p.touch();src=core.MidcltSource(p)
            with patch("core.subprocess.run") as call:
                with self.assertRaises(ValueError):src.get("pool.delete")
                call.assert_not_called()
                call.return_value.stdout=b'{"version":"demo"}'
                self.assertEqual(core.version(src)["version"],"demo")
                self.assertEqual(call.call_args.args[0],[str(p.resolve()),"call","system.info"])
