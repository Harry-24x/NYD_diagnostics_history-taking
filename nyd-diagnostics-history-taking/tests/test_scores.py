import importlib.util
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('check_scores',Path(__file__).resolve().parents[1]/'scripts'/'check_scores.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def record(scores=None):
    return {'scores':{str(k):v for k,v in (m.MAX if scores is None else scores).items()},'unobservable':[18,21],'system_review':'complete'}

class Scores(unittest.TestCase):
    def test_full(self):
        x=m.validate(record()); self.assertEqual(x['total_out_of_100'],100); self.assertEqual(x['observable_points'],96)
    def test_84(self):
        s=m.MAX.copy(); s.update({5:4,6:3,9:3,16:2,17:2,23:2,24:1,25:2,27:2,28:1})
        x=m.validate(record(s)); self.assertEqual(x['total_out_of_100'],84); self.assertEqual(x['observable_points'],80); self.assertEqual(x['deductions'],16); self.assertEqual(x['groups']['present_illness']['score'],28); self.assertEqual(x['groups']['technique']['score'],14)
    def test_zero(self):
        d=record({k:0 for k in m.MAX}); d['unobservable']=[]; self.assertEqual(m.validate(d)['total_out_of_100'],0)
    def test_invalid(self):
        d=record(); d['scores']['5']=9
        with self.assertRaises(ValueError):m.validate(d)
    def test_no_14_points(self):
        d=record();d['scores']['14']=1
        with self.assertRaises(ValueError):m.validate(d)
    def test_missing(self):
        d=record(); del d['scores']['7']
        with self.assertRaises(ValueError):m.validate(d)
    def test_partial(self):
        d=record(); d['scores']['5']=None
        x=m.validate(d); self.assertIsNone(x['total_out_of_100']);self.assertEqual(x['observable_max'],88)
    def test_bool_rejected(self):
        d=record(); d['scores']['1']=True
        with self.assertRaises(ValueError):m.validate(d)
if __name__=='__main__':unittest.main()
