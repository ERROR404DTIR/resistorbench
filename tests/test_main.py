import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import decode_bands,decode_smd
class Tests(unittest.TestCase):
 def test_four_band(self):
    r=decode_bands(["brown","black","red","gold"]); self.assertEqual(r["ohms"],1000); self.assertEqual(r["tolerance_percent"],5)
 def test_five_band(self):
    r=decode_bands(["brown","black","black","brown","brown"]); self.assertEqual(r["ohms"],1000); self.assertEqual(r["tolerance_percent"],1)
 def test_smd_codes(self):
    self.assertEqual(decode_smd("472"),4700); self.assertEqual(decode_smd("1002"),10000); self.assertEqual(decode_smd("4R7"),4.7)
 def test_bad_colour(self):
    with self.assertRaises(ValueError): decode_bands(["pink","black","red","gold"])
 def test_bad_smd(self):
    with self.assertRaises(ValueError): decode_smd("12")
if __name__=="__main__": unittest.main()
