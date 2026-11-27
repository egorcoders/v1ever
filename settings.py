import os

from dotenv import load_dotenv

load_dotenv()

STUDENTS_BASE_URL = os.getenv("STUDENTS_BASE_URL", "http://194.87.126.16")
REQUEST_TIMEOUT = float(os.getenv("REQUEST_TIMEOUT", "10"))
PUT_STUDENT_ID = os.getenv("PUT_STUDENT_ID", "1442")
