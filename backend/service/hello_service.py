from dao.hello_dao import HelloDao

class HelloService:
    def __init__(self):
        self.hello_dao = HelloDao()

    def get_hello(self) -> str:
        return self.hello_dao.get_hello()