#post请求体JSON传参
#Content-Type:application/json时即JSON传参

import requests
import json
url = 'https://www.httpbin.org/post'
#json参数-字典格式
# d = {
#     "key1": "value1",
#     "key2": "value2"
# }
# req = requests.post(url, json=d)
# print(req.json())

#json用data传参
d = {
    "key1": "value1",
    "key2": "value2"
}
#str转换为json数据
data_json = json.dumps(d)
req = requests.post(url, data=data_json)
print(req.json())