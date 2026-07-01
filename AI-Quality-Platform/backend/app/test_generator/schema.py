from pydantic import BaseModel


class GeneratedTestCases(BaseModel):

    manual_tests: list[str]

    pytest_tests: list[str]

    appium_tests: list[str]

    regression_tests: list[str]

    edge_cases: list[str]