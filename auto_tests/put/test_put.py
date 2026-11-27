import json
from pathlib import Path

import allure
import pytest

from auto_tests.models import GetStudentResponse, UpdateStudentResponse
from base.response import check_status, check_student
from base.utils.main import build_params, load_cases, unique_body
from settings import PUT_STUDENT_ID

CASES = load_cases(Path(__file__).with_name("data.csv"))


@allure.feature("Students API")
@allure.story("PUT /student/{student_id}")
@pytest.mark.parametrize("case", build_params(CASES))
def test_put(students_client, case):
    allure.dynamic.title(case["description"])
    path = case["path"]
    student_id = None
    if "{student_id}" in path:
        if not PUT_STUDENT_ID.isdecimal() or int(PUT_STUDENT_ID) <= 0:
            pytest.skip("Укажи ID своего тестового студента в PUT_STUDENT_ID")
        student_id = int(PUT_STUDENT_ID)
        path = path.format(student_id=student_id)
        response = students_client.request("GET", path)
        original = check_status(response, 200, 1, GetStudentResponse).student
        assert original.id == student_id
    elif path == "/student/0":
        response = students_client.request("GET", path)
        check_status(response, 200, 0, GetStudentResponse)

    body = unique_body(case["body"]) or None
    response = students_client.request(case["method"], path, body, case["headers"])
    data = check_status(
        response, case["expected_code"], case["expected_status"], UpdateStudentResponse
    )
    if case["expected_status"] == 1:
        assert data.student.id == student_id
        assert data.student.phone_no == original.phone_no
        check_student(data.student, json.loads(body))
