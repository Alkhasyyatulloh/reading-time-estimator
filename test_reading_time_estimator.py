import unittest
from reading_time_estimator import estimate, format_minutes
class T(unittest.TestCase):
    def test_estimate(self):
        words,minutes=estimate(" ".join(["word"]*300),150)
        self.assertEqual(words,300); self.assertEqual(minutes,2.0)
    def test_format(self): self.assertEqual(format_minutes(1.5),"1m 30s")
if __name__=="__main__": unittest.main()
