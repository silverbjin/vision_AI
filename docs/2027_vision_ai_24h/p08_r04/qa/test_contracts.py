import unittest
from validate_r04 import validate_sessions,validate_ids,validate_history,validate_paths,decision,metrics,validate_fixed_test
class Contracts(unittest.TestCase):
 def test_session_map_24x50(self):
  rows=[dict(period=f'P{i:02}',evidence=f'E{i:02}',day=(i-1)//8+1,minutes=[50]) for i in range(1,25)]
  validate_sessions(rows)
  rows[0]['minutes']=[49]
  with self.assertRaises(ValueError):validate_sessions(rows)
 def test_unique_slide_ids(self):
  ids=[f'P{i:02}-S{j:02}' for i in range(1,25) for j in range(1,7)]
  validate_ids(ids)
  with self.assertRaises(ValueError):validate_ids(ids[:-1]+[ids[0]])
 def test_gate_history_immutable(self):
  old={'synthetic_inspection_effectiveness':'FAIL','rights_and_group':'HOLD'}
  validate_history(old,dict(old))
  with self.assertRaises(ValueError):validate_history(old,dict(old,synthetic_inspection_effectiveness='PASS'))
 def test_allowlist_no_private(self):
  validate_paths(['student/lab_guides/P01_LAB_KO.md','qa/test_contracts.py'])
  for p in ['../secret','private/answer.md','student/MUTATION_SOLUTIONS_KO.md','model.pt','raw.jpg']:
   with self.subTest(p=p),self.assertRaises(ValueError):validate_paths([p])
 def test_zero_coverage_na(self):
  r=metrics([('NG','REVIEW'),('OK','ERROR')])
  self.assertEqual(r['coverage'],0);self.assertIsNone(r['recall']);self.assertIsNone(r['f1'])
 def test_error_never_ok(self):
  for x in [None,float('nan'),float('inf'),-1,2]:
   self.assertEqual(decision(x,.4,.6),'ERROR')
  self.assertEqual(decision(.4,.4,.6),'REVIEW');self.assertEqual(decision(.6,.4,.6),'NG')
 def test_frozen_test_no_leak(self):
  v=[dict(id=1,split='test',group='a',label='NG'),dict(id=2,split='train',group='b',label='OK')]
  validate_fixed_test(v,v)
  with self.assertRaises(ValueError):validate_fixed_test(v,[dict(v[0],label='OK'),v[1]])
  with self.assertRaises(ValueError):validate_fixed_test(v,[v[0],dict(v[1],group='a')])
