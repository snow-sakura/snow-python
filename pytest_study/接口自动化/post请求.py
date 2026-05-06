 # 1、简单的post请求
import requests
req = requests.post('https://www.httpbin.org/post')
#print(req)
#print(req.text)
print(req.json(),type(req.json()))