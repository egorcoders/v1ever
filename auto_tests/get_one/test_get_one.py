from pathlib import Path

import allure
import pytest

from auto_tests.models import GetStudentResponse, GetStudentsResponse
from base.response import check_status
from base.utils.main import build_params, load_cases

CASES = load_cases(Path(__file__).with_name("data.csv"))


@allure.feature("Students API")
@allure.story("GET /student/{student_id}")
@pytest.mark.parametrize("case", build_params(CASES))
def test_get_one(students_client, case):
    allure.dynamic.title(case["description"])
    path = case["path"]
    student_id = None
    if "{student_id}" in path:
        response = students_client.request("GET", "/student")
        students = check_status(response, 200, 1, GetStudentsResponse).students
        if not students:
            pytest.skip("Список студентов пуст")
        student_id = students[0].id
        path = path.format(student_id=student_id)

    response = students_client.request(case["method"], path)
    data = check_status(
        response, case["expected_code"], case["expected_status"], GetStudentResponse
    )
    if student_id is not None:
        with allure.step("Проверить ID студента"):
            assert data.student.id == student_id
