import json
from pathlib import Path

import allure
import pytest

from auto_tests.models import CreateStudentResponse
from base.response import check_status, check_student, get_student_id
from base.utils.main import build_params, load_cases, unique_body

CASES = load_cases(Path(__file__).with_name("data.csv"))


@allure.feature("Students API")
@allure.story("POST /student")
@pytest.mark.parametrize("case", build_params(CASES))
def test_post(students_client, created_students, case):
    allure.dynamic.title(case["description"])
    body = unique_body(case["body"]) or None
    response = students_client.request(
        case["method"], case["path"], body, case["headers"]
    )

    student_id = get_student_id(response)
    if student_id is not None:
        created_students.add(student_id)

    data = check_status(
        response, case["expected_code"], case["expected_status"], CreateStudentResponse
    )
    if case["expected_status"] == 1:
        assert student_id is not None
        check_student(data.student, json.loads(body))
