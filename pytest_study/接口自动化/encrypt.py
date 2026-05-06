import execjs
import os

rootPath = os.path.dirname(__file__)
jsPath = os.path.join(rootPath,'md5.js')

class ExecJS(object):
    __instance__ = False
    def __get__js(self,name):
        js_str = ''
        with open(name,'r',encoding='utf-8') as f:
            line = f.readline()
            while line:
                js_str = js_str + line
                line = f.readline()
        return js_str


    def get_encrypt_password(self,function,*args):
        ctx = execjs.compile(self.__get__js(jsPath))
        return ctx.call(function,*args)