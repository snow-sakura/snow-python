#提取JSON内容

import requests
url = 'https://www.httpbin.org/json'
res = requests.get(url)
print(res.status_code)

#获取响应体内容
content = res.json() #获取接口响应的json内容
print(content,type(content))

#提取json内容
author = content['slideshow']['author'] #提取json内容
print(author)