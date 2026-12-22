from pydantic import BaseModel, Field
from helper.enum.question_type_enum import QuestionType

class QuestionModel(BaseModel):
    question_type: QuestionType = QuestionType.SCALE_1_4
    abbreviation: str = Field(..., min_length=1)
    question_text: str = Field(..., min_length=1)
