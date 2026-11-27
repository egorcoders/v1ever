import allure

from auto_tests.models import ErrorResponse


@allure.step("Проверить HTTP-код и структуру ответа")
def check_status(response, expected_code, expected_status, model):
    assert response.status_code == expected_code, (
        f"Ожидали HTTP {expected_code}, получили {response.status_code}: "
        f"{response.text[:300]}"
    )
    if expected_status is None:
        content_type = response.headers.get("Content-Type", "").lower()
        if "json" in content_type or response.content.lstrip().startswith((b"{", b"[")):
            return ErrorResponse.model_validate_json(response.content)
        return None

    assert "json" in response.headers.get("Content-Type", "").lower()
    schema = model if expected_status == 1 else ErrorResponse
    return schema.model_validate_json(response.content)


def get_student_id(response):
    try:
        data = response.json()
        student_id = data["student"]["id"]
        if (
            type(data["status"]) is int
            and data["status"] == 1
            and type(student_id) is int
            and student_id > 0
        ):
            return student_id
    except (ValueError, KeyError, TypeError):
        pass
    return None


@allure.step("Сравнить данные студента с запросом")
def check_student(student, body):
    for field, expected in body.items():
        actual = getattr(student, field)
        if field == "status" and actual in ("0", "1"):
            actual = int(actual)
        assert actual == expected, f"{field}: ожидали {expected!r}, получили {actual!r}"
