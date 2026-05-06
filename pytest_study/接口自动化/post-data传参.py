#post请求的data传参
#Content-Type:application/x-www-form-urlencoded时即data传参

import requests
url = 'https://www.httpbin.org/post'
#data参数-字典格式
# d = {
#     'key1':'value1',
#     'key2':'value2'
# }
# res = requests.post(url,data=d)
# print(res.text)
# print(res.json())

#data参数-字符串格式
str = 'key1=value1&key2=value2'
res = requests.post(url,data=str)
# print(res.text)
print(res.json())