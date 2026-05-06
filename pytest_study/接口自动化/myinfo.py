# 模拟个人档案接口
# 档案接口地址 http://8.141.14.188:8080/zentao/my-profile.html?onlybody=yes

import requests
from login import login
from globalManager import GlobalManager

gm = GlobalManager()

def get_profile():
    url = 'http://8.141.14.188:8080/zentao/my-profile.html'
    query_info = {
        'onlybody': 'yes'
    }
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36'
    }
    res = gm.get_value('session').get(url, params=query_info, headers=headers)
    return  res.text

#1、登录
login()
#2、个人档案
res = get_profile()
print(res)