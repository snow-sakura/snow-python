#request模拟headers传参

#Post中添加headers的参数传递
import requests
# url = 'https://www.httpbin.org/post?name=xiaoming&age=18'
# headers = {
#     'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36',
#     'Accept-Encoding':'gzip, deflate, br',
#     'Connection':'keep-alive',
#     'Content-Type':'application/x-www-form-urlencoded'
# }
# req = requests.post(url,headers=headers)
# print(req.json())

#Get中添加headers的参数传递
url = 'https://www.httpbin.org/get?name=xiaoming&age=18'
headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36',
    'Content-Type':'application/x-www-form-urlencoded'
}
req = requests.get(url,headers=headers)
print(req.json())