import csv
import json
from uuid import uuid4

import pytest


def load_cases(path):
    with path.open(encoding="utf-8", newline="") as file:
        cases = list(csv.DictReader(file, delimiter=";"))
    for case in cases:
        case["headers"] = json.loads(case["headers"]) if case["headers"] else {}
        case["expected_code"] = int(case["expected_code"])
        status = case["expected_status"]
        case["expected_status"] = int(status) if status else None
    return cases


def build_params(cases):
    params = []
    for case in cases:
        marks = pytest.mark.exploratory if case["status"] == "exploratory" else ()
        params.append(pytest.param(case, id=case["id"], marks=marks))
    return params


def unique_body(body):
    uid = uuid4()
    return body.replace("{unique}", uid.hex[:12]).replace(
        "{phone}", f"+79{uid.int % 10**9:09d}"
    )
