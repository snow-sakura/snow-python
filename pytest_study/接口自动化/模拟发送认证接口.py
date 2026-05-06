#模拟发送认证接口 auth

#基本身份认证
import requests
from requests.auth import HTTPBasicAuth

# url = 'https://httpbin.org/basic-auth/user/pass'
# res = requests.get(url,auth=HTTPBasicAuth('user','pass'))
# print(res.json())

#摘要式身份认证
from requests.auth import HTTPDigestAuth

from 接口自动化.模拟headers传参 import headers

url = 'https://httpbin.org/digest-auth/auth/user/pass'
res = requests.get(url,auth=HTTPDigestAuth('user','pass'))
print(res.json())

#Token身份认证
#需事先模拟登录获取token
url = 'https://httpbin.org/bearer'
headers = {
    'Authorization':'Bearer 123456'
}
res = requests.post(url,headers=headers)
print(res.text)