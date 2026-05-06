# 自定义异常
class MyCustomError(BaseException):

    def __init__(self, message):
        super().__init__(message) # 调用父类的初始化方法
        self.message = message

    def __str__(self):
        self.handle() # 调用自定义的处理方法
        return self.message + '!!!'

    def handle(self):
        print('自定义异常的处理')


try:
    raise MyCustomError('自定义异常')
except MyCustomError as e:
    print(e)