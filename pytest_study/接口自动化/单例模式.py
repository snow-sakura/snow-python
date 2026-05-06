class GlobaiManager(object):
    """模块间共享变量"""
    __globaldict = {}
    __instance = False
    def get_value(self, name):
        try:
            return self.__globaldict[ name]
        except KeyError as e:
            print("获取的变量名称：{}不存在！！！！！！！！！！！！！！！".format(name))
    def set_value(self, name, value):
        self.__globaldict[name] = value

    def __new__(cls, *args, **kwargs):
         #单例，固定写法
        if cls.__instance == False:
            cls.__instance = super().__new__(cls, *args, **kwargs)
        return cls.__instance
if __name__ == '__main__':
    gm = GlobaiManager()
    gm.set_value('name', 'xiaomi')
    print(gm.get_value('name'))