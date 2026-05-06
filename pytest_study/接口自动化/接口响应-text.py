#接口响应-text/html
import requests
import re
url = 'https://www.httpbin.org/html'
res = requests.get(url)
print(res.status_code) #接口响应的状态码

#响应内容
content = res.text #获取接口响应的文本内容
print(content)
#解析响应体内容
res1 = re.findall('<h1>(.*?)</h1>', content)[0]
print(res1)