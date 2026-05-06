#1、简单的get请求
# import requests
# req = requests.get('https://www.httpbin.org/get')
# print(req)
# print(req.text)

#2、拆分服务器地址和接口路径
from urllib.parse import urljoin
import requests
base_url = 'https://www.httpbin.org'
api_url = '/get'
url = urljoin(base_url,api_url)
print(url)
res = requests.get(url)
print(res.json())