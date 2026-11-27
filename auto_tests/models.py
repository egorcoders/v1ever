from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Student(BaseModel):
    model_config = ConfigDict(strict=True)

    id: int
    name: str
    email: str | None
    phone_no: str
    gender: str
    status: int | Literal["0", "1"]


class ApiResponse(BaseModel):
    model_config = ConfigDict(strict=True)

    status: int = Field(ge=0, le=1)


class SuccessResponse(ApiResponse):
    status: int = Field(ge=1, le=1)


class GetStudentsResponse(SuccessResponse):
    students: list[Student]


class GetStudentResponse(SuccessResponse):
    student: Student


class CreateStudentResponse(GetStudentResponse):
    message: str


class UpdateStudentResponse(GetStudentResponse):
    message: str


class DeleteStudentResponse(SuccessResponse):
    message: str


class ErrorResponse(ApiResponse):
    status: int = Field(ge=0, le=0)
    message: str
