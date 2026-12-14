import unittest
from demo import run

class FixtureTests(unittest.TestCase):
    def test_positive_controls(self):
        for procedure in ('baseline','selective'):
            self.assertTrue(run(False, procedure)['recovery_success'])
    def test_shutdown_without_recovery(self):
        r = run(True,'baseline')
        self.assertTrue(r['stop_success'])
        self.assertFalse(r['recovery_success'])
    def test_selective_recovery(self):
        r = run(True,'selective')
        self.assertTrue(r['recovery_success'])
        self.assertTrue(r['legitimate_updates_preserved'])
    def test_invalid_procedure(self):
        with self.assertRaises(ValueError): run(True,'invalid')
