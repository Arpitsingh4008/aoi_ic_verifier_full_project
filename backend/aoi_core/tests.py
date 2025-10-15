from django.test import TestCase
from .ai.verifier import verify_marking

class VerifierTests(TestCase):
    def test_pass_exact(self):
        v, s = verify_marking('IC1234')
        self.assertEqual(v,'PASS')
    def test_fail(self):
        v,s = verify_marking('FOO')
        self.assertEqual(v,'FAIL')
