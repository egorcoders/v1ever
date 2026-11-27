import json

import allure
import pytest
import requests

from auto_tests.models import CreateStudentResponse, DeleteStudentResponse
from base.client import StudentsClient
from base.response import check_status, check_student, get_student_id
from base.utils.main import unique_body


@pytest.fixture
def students_client():
    with requests.Session() as session:
        client = StudentsClient(session)
        try:
            yield client
        finally:
            allure.attach(
                "\n".join(client.log) or "Запросы не выполнялись",
                name="test.log",
                attachment_type=allure.attachment_type.TEXT,
            )


@pytest.fixture
def created_students(students_client):
    ids = set()
    yield ids
    for student_id in ids:
        response = students_client.request("DELETE", f"/student/{student_id}")
        check_status(response, 200, 1, DeleteStudentResponse)


@pytest.fixture
def create_student(students_client, created_students):
    def create():
        with allure.step("Создать своего студента для DELETE"):
            body = unique_body(
                '{"name":"QA {unique}","email":"qa.{unique}@example.com",'
                '"phone_no":"{phone}","gender":"male","status":1}'
            )
            response = students_client.request(
                "POST", "/student", body, {"Content-Type": "application/json"}
            )
            student_id = get_student_id(response)
            if student_id is not None:
                created_students.add(student_id)
            data = check_status(response, 200, 1, CreateStudentResponse)
            assert student_id is not None
            check_student(data.student, json.loads(body))
            return student_id

    return create
