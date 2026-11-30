"""
HOW TO run this test:

From the command line:
    execute
    $ python -m unittest -v validation2.py

    You may need to execute python3 (or python3.exe on Windows)

From PyCharm:
    1) under menu item "Run" select "Run" to run validation2 once
    2) under menu item "Run" select "Edit configuration"
    3) in the "Parameters" field, enter -v
    4) run again in PyCharm
"""

import unittest

from plateelement import *

class TestPlateElement(unittest.TestCase):

    def setUp(self):
        # define sample values
        f = open('examples.csv','r')

        # read and organize the test cases
        self.tests = []
        for line in f:
            data = np.array(line.split(','),dtype=float)

            X1 = data[0:2]
            X2 = data[2:4]
            X3 = data[4:6]

            params = {'E':data[6],'nu':data[7]}

            U1 = data[8:10]
            U2 = data[10:12]
            U3 = data[12:14]

            F1 = data[14:16]
            F2 = data[16:18]
            F3 = data[18:20]

            element = PlateElement(X1,X2,X3,params)
            element.setDisp(U1,U2,U3)

            self.tests.append([element,F1,F2,F3])

        f.close()
    def test_F1(self):
        for test in self.tests:
            with self.subTest(example=test):
                F1 = test[0].getF1()

                if not np.allclose(F1,test[1],rtol=1e-7,atol=1e-9):
                    raise AssertionError('Incorrect force F1. Address issues.')

    def test_F2(self):
        for test in self.tests:
            with self.subTest(example=test):
                F2 = test[0].getF2()

                if not np.allclose(F2,test[2],rtol=1e-7,atol=1e-9):
                    raise AssertionError('Incorrect force F2. Address issues.')

    def test_F3(self):
        for test in self.tests:
            with self.subTest(example=test):
                F3 = test[0].getF3()

                if not np.allclose(F3,test[3],rtol=1e-7,atol=1e-9):
                    raise AssertionError('Incorrect force F3. Address issues.')
if __name__ == '__main__':
    unittest.main()