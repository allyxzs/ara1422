import json, math, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from rocket_lab.core import DEMO_INPUT, analyze, chart_svg, demo, stages_total_dv
from rocket_lab.server import make_server
from rocket_lab.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class CoreTest(unittest.TestCase):
    def test_demo_delta_v(self):
        r = analyze(DEMO_INPUT)
        self.assertAlmostEqual(r["delta_v_m_s"], 320*9.80665*math.log(120000/18000), places=1)
    def test_mass_ratio_and_propellant(self):
        r = analyze(DEMO_INPUT)
        self.assertAlmostEqual(r["mass_ratio"], 6.6667, places=3)
        self.assertEqual(r["propellant_kg"], 102000)
        self.assertAlmostEqual(r["propellant_fraction"], 0.85, places=3)
    def test_verdict_short_and_feasible(self):
        self.assertEqual(analyze(DEMO_INPUT)["verdict"], "short")
        self.assertEqual(analyze({**DEMO_INPUT, "target_dv_m_s": 5000})["verdict"], "feasible")
    def test_propellant_for_target(self):
        r = analyze({**DEMO_INPUT, "target_dv_m_s": 5000})
        self.assertLess(r["propellant_for_target_kg"], r["propellant_kg"])
    def test_validation(self):
        for bad in ({**DEMO_INPUT, "dry_mass_kg": 120000}, {**DEMO_INPUT, "isp_s": 0},
                    {**DEMO_INPUT, "payload_kg": 99999}, {"isp_s": 320}):
            with self.assertRaises(ValueError):
                analyze(bad)
    def test_stages_sum(self):
        total = stages_total_dv([{"isp_s":300,"wet_mass_kg":400000,"dry_mass_kg":60000},
                                 {"isp_s":350,"wet_mass_kg":120000,"dry_mass_kg":18000}])
        self.assertGreater(total, 11000)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("#fb923c", chart_svg())
    def test_demo_fixed(self):
        self.assertEqual(demo()["result"], analyze(DEMO_INPUT))

class I18nTest(unittest.TestCase):
    def test_dictionaries_same_keys(self):
        m = re.search(r"var I18N=(\{.*?\});\nvar FIELDS", PAGE, re.S)
        d = json.loads(m.group(1))
        self.assertEqual(set(d), {"en", "pt", "es"})
        self.assertEqual(set(d["en"]), set(d["pt"]))
        self.assertEqual(set(d["en"]), set(d["es"]))
    def test_selector_and_storage(self):
        for token in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara1422-lang"):
            self.assertIn(token, PAGE)
    def test_readmes_exist_and_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                txt = f.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, txt)

class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = make_server(0)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
    def test_health_and_demo(self):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/api/health") as r:
            self.assertEqual(json.load(r), {"ok": True, "agente": "ara1422", "porta": 14220})
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/api/demo") as r:
            self.assertIn("delta_v_m_s", json.load(r)["result"])
    def test_post_lab(self):
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/lab",
            data=json.dumps(DEMO_INPUT).encode(), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.load(r)["result"]["verdict"], "short")

if __name__ == "__main__":
    unittest.main()
