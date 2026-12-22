from config.faker_config import FakerConfig
from helper.enum.question_type_enum import QuestionType
from model.question_model import QuestionModel

class QuestionData:
    @staticmethod
    def get_question_data(question_type: QuestionType = QuestionType.SCALE_1_4) -> QuestionModel:
        faker = FakerConfig().getFaker()
        return QuestionModel(
            question_type=question_type,
            abbreviation=faker.lexify(text="??????").upper(),
            question_text=faker.sentence(nb_words=6),
        )
