from faker import Faker
from faker.providers import internet

class FakerConfig:
    def __init__(self):
        self.faker = Faker()
        self.faker.add_provider(internet)

    def getFaker(self):
        return self.faker