# request模拟cookies传参

#Get请求
import requests

from 接口自动化.模拟headers传参 import headers

url = 'https://www.httpbin.org/cookies'

query_data = {
    'name':'xiaoming',
    'age':18
}
headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36',
    'Content-Type':'application/x-www-form-urlencoded'
}
cookies = {
    'sessionId':'123456'
}
req = requests.get(url,params=query_data,headers=headers,cookies=cookies)
print(req.json())