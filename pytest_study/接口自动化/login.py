#md5(md5(password) + rand)
import requests
from encrypt import ExecJS
from globalManager import GlobalManager

gm = GlobalManager()

def login():
    # 创建会话保存器
    session = requests.session()
    gm.set_value('session',session)
    # 1. 首次访问登录页面，获取初始 cookies
    url_cookie = 'http://8.141.14.188:8080/zentao/user-login-L3plbnRhby9jb21wYW55LWJyb3dzZS5odG1s.html '
    headers_cookie = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36',
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Referer': 'http://8.141.14.188:8080/zentao/company-browse.html'
    }
    res_cookie = gm.get_value('session').get(url_cookie, headers=headers_cookie)  # 先访问一次获取 cookies
    res_login_cookies = requests.utils.dict_from_cookiejar(res_cookie.cookies)
    print(f"第 1 步 - 访问登录获取cookies：{res_login_cookies}")

    # 2. 获取rand 值
    url_rand = 'http://8.141.14.188:8080/zentao/user-refreshRandom.html'
    headers_rand = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36',
        'X-Requested-With': 'XMLHttpRequest',
        'Referer': 'http://8.141.14.188:8080/zentao/user-login-L3plbnRhby9jb21wYW55LWJyb3dzZS5odG1s.html',
        'Accept': '*/*',
    }
    res_rand = gm.get_value('session').get(url_rand, headers=headers_rand)
    print(f"第 2 步 - Rand 值：{res_rand.text}")
    # 3. 加密密码：md5(md5(password) + rand)
    password = 'Xm123456'
    e = ExecJS()
    step1 = e.get_encrypt_password('md5', password)
    step2 = e.get_encrypt_password('md5', step1 + res_rand.text)
    print(f"第 3 步 - 加密后的密码：{step2}")

    # 4. 提交登录表单
    url_login = 'http://8.141.14.188:8080/zentao/user-login.html'
    data_login = {
        'account': 'xiaomi',
        'password': step2,
        'passwordStrength': '1',
        'referer': '/zentao/company-browse.html',
        'verifyRand': res_rand.text,
        'keepLogin': '0',
        'captcha': ''
    }

    headers_login = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36',
        'Referer': 'http://8.141.14.188:8080/zentao/user-login-L3plbnRhby9jb21wYW55LWJyb3dzZS5odG1s.html',
        'X-Requested-With': 'XMLHttpRequest',
        'Origin': 'http://8.141.14.188:8080',
        'Content-Type': 'application/x-www-form-urlencoded',
        'Accept': '*/*',
    }

    res = gm.get_value('session').post(url_login, data=data_login, headers=headers_login)
    print(f"第 4 步 - 登录请求状态码：{res.status_code}")
    print(f"响应内容：{res.text}")