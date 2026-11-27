from pathlib import Path

import allure
import pytest

from auto_tests.models import GetStudentsResponse
from base.response import check_status
from base.utils.main import build_params, load_cases

CASES = load_cases(Path(__file__).with_name("data.csv"))


@allure.feature("Students API")
@allure.story("GET /student")
@pytest.mark.parametrize("case", build_params(CASES))
def test_get_all(students_client, case):
    allure.dynamic.title(case["description"])
    response = students_client.request(case["method"], case["path"])
    check_status(
        response, case["expected_code"], case["expected_status"], GetStudentsResponse
    )
