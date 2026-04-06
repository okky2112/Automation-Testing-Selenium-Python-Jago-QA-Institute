import unittest

class TestValidation(unittest.TestCase):
    
    # membandingkan 2 value yang sama, sesama huruf besar
    def test_verify_upper(self):
        self.assertEqual('jago qa'.upper(), 'JAGO QA')
    
    # membandingkan 2 number yang sama
    def test_verify_number(self):
        self.assertEqual(420, int(420.51))

    # membandingkan 2 list yang berbeda
    def test_verify_list(self):
        self.assertNotEqual([2,3,4], [8,9,26])
        
if __name__ == '__main__':
    unittest.main()