from typing import Any
from tester.core import Test, FuncExecResult
from tester.base import TesterBase
from tester.enums import Status


class TesterFunctions:
    def assertEqual(self, a: Any, b: Any) -> None:
        def assertEqualFunc(a: Any, b: Any):
            success: bool = a == b
            message: str = Status.SUCCESS if success else "Mismatched values."
            return FuncExecResult(
                str_expression=f"{a} == {b}",
                status=Status.SUCCESS if success else Status.FAIL,
                message=message
            )

        test: Test = Test(test_func=assertEqualFunc, func_args=(a, b))
        self.tests.append(test)
