#接口响应-静态文件

import requests
res = requests.get('https://www.httpbin.org/robots.txt')
print(res.status_code) #接口响应的状态码

#响应内容
content = res.content
print(content,type(content)) #接口响应的二进制内容

#写入文件
with open('robots.txt','wb') as f:
    f.write(content)
