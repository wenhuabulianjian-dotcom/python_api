from faker import Faker

# 初始化 Faker，使用英文环境（为了适配国外的 restful-booker 接口）
fake = Faker("en_US")

class DataFaker:
    @staticmethod
    def get_random_first_name():
        return fake.first_name()

    @staticmethod
    def get_random_last_name():
        return fake.last_name()

    @staticmethod
    def get_random_price():
        return fake.random_int(min=50, max=5000) # 生成 50 到 5000 之间的随机价格