#通过requests模拟https请求，验证ssl证书
import requests
import urllib3
from urllib3.exceptions import InsecureRequestWarning

urllib3.disable_warnings(InsecureRequestWarning)
url = 'https://www.httpbin.org/post'
req = requests.post(url, verify=False) #忽略证书验证关闭ssl验证
print(req.json())