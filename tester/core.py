from typing import Callable, Any
from dataclasses import dataclass
from tester.enums import Status

@dataclass
class FuncExecResult:
    str_expression: str
    status: Status
    message: str

@dataclass
class Test:
    test_func: Callable[..., bool]
    func_args: tuple[Any]
    result: FuncExecResult | None = None

    def execute(self) -> None:
        self.result = self.test_func(*self.func_args)

@dataclass
class NumberedTest:
    test_number: int
    test: Test
