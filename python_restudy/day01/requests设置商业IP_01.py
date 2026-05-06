import requests
import random

# 向ip池服务器发送请求
ip_resp = requests.get(url='http://webapi.http.zhimacangku.com/getip?num=20&type=2&pro=110000&city=110200&yys=0&port=1&pack=191957&ts=0&ys=0&cs=0&lb=1&sb=0&pb=4&mr=1&regions=')

print(ip_resp)
if ip_resp.status_code == 200:
    # 获取相应内容
    data = ip_resp.json()
    print(data)
    # 判断ip是否成功返回
    if data.get('code') == 0:
        # 获取ip地址们
        ip_list = data.get('data')
        ip_info = random.choice(ip_list)
        print(ip_info)

        resp = requests.get('https://www.baidu.com',
                            proxies={
                                # http://123.115.201.91:4225
                                'http': f'http://{ip_info["ip"]}:{ip_info["port"]}'
                            })
        print(resp)

