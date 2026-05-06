#query查询字符串传参
import requests

#1、 post请求传递query查询字符串参数
# url = 'https://www.httpbin.org/post'
# d = {
#     "name": "xiaoming",
#     "age": 18
# }
# d1 = {
#     "sya": "hello,python!",
# }
# req = requests.post(url,params=d,data=d1)
# print(req.json())
#2、 get请求传递query查询字符串参数
url = 'https://www.httpbin.org/get'
d = {
    "name": "xiaoming",
    "age": 18
}
req = requests.get(url,params=d)
print(req.json())