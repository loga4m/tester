# /suit.py

# Module that implements a basic testing lib.

import functools
from tester.core import Test, NumberedTest, FuncExecResult
from tester.test_functions import TesterBase, TesterFunctions
from tester.enums import Status
from tester import printing as printutils


class Tester(TesterBase, TesterFunctions):
    def run_tests(self):
        printutils.print_intro(self.unit_test_name)
        
        for i in range(len(self.tests)):
            test: Test = self.tests[i]
            test.execute()

            printutils.print_indicator(test.result.status)

            if test.result.status == Status.FAIL:
                self.failed_tests.append(
                    NumberedTest(
                        test_number=i + 1,
                        test=test
                    )
                )

        print() # one new line after status indicator bar
        printutils.print_failed_tests(self.failed_tests)
        printutils.print_summary(len(self.tests), len(self.failed_tests))

