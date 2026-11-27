from pathlib import Path

import allure
import pytest

from auto_tests.models import DeleteStudentResponse, GetStudentResponse
from base.response import check_status
from base.utils.main import build_params, load_cases

CASES = load_cases(Path(__file__).with_name("data.csv"))


@allure.feature("Students API")
@allure.story("DELETE /student/{student_id}")
@pytest.mark.parametrize("case", build_params(CASES))
def test_delete(students_client, created_students, create_student, case):
    allure.dynamic.title(case["description"])
    path = case["path"]
    student_id = None
    if "{student_id}" in path:
        student_id = create_student()
        path = path.format(student_id=student_id)

    response = students_client.request(case["method"], path)
    check_status(
        response, case["expected_code"], case["expected_status"], DeleteStudentResponse
    )
    if student_id is not None:
        created_students.discard(student_id)
        response = students_client.request("GET", path)
        check_status(response, 200, 0, GetStudentResponse)
