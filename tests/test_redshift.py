import json, os, re, sys, unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from redshift_calc.core import analyze, demo, grafico_svg
from redshift_calc.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_z_half(self):
        r=demo(); self.assertAlmostEqual(r["redshift_z"],0.5,places=5)
        self.assertAlmostEqual(r["scale_factor"],2/3,places=5)
    def test_no_shift(self):
        r=analyze(656.28,656.28); self.assertEqual(r["redshift_z"],0.0); self.assertEqual(r["velocity_km_s"],0.0)
    def test_velocity_below_c(self):
        self.assertLess(analyze(6562.8,656.28)["beta"],1.0)
    def test_lookback_grows(self):
        self.assertLess(analyze(800,656.28)["lookback_gyr"],analyze(2000,656.28)["lookback_gyr"])
    def test_invalid(self):
        with self.assertRaises(ValueError): analyze(-1,656.28)
        with self.assertRaises(ValueError): analyze(900,656.28,5)
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("<svg",grafico_svg())
class I18n(unittest.TestCase):
    def test_keys_parity(self):
        m=re.search(r"const I18N=(\{.*?\});\nlet lang",PAGE,re.S)
        d=json.loads(m.group(1))
        self.assertEqual(set(d),{"en","pt","es"})
        self.assertEqual(set(d["en"]),set(d["pt"])); self.assertEqual(set(d["en"]),set(d["es"]))
    def test_selector_and_storage(self):
        for s in ['data-lang="en"','data-lang="pt"','data-lang="es"','localStorage','ara1442-lang']:
            self.assertIn(s,PAGE)
    def test_readmes(self):
        en=open(os.path.join(ROOT,"README.md"),encoding="utf-8").read()
        self.assertIn("README.pt-BR.md",en); self.assertIn("README.es.md",en)
        for f in ["README.pt-BR.md","README.es.md"]:
            self.assertIn("README.md",open(os.path.join(ROOT,f),encoding="utf-8").read())
if __name__=="__main__": unittest.main()
