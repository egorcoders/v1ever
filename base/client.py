import allure
import requests

from settings import REQUEST_TIMEOUT, STUDENTS_BASE_URL


class StudentsClient:
    def __init__(self, session):
        self.session = session
        self.log = []

    def request(self, method, path, body=None, headers=None):
        url = STUDENTS_BASE_URL.rstrip("/") + path
        with allure.step(f"{method} {path}"):
            try:
                response = self.session.request(
                    method,
                    url,
                    data=body.encode("utf-8") if body is not None else None,
                    headers=headers,
                    timeout=REQUEST_TIMEOUT,
                    allow_redirects=False,
                )
            except requests.RequestException as error:
                self.log.append(f"{method} {path} -> {error}")
                raise
            self.log.append(f"{method} {path} -> HTTP {response.status_code}")
            return response
