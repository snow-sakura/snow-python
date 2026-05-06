# 测试禅道登录的不同密码和账号组合
import requests
from encrypt import ExecJS
import time

def test_login(account, password):
    """测试登录"""
    session = requests.Session()
    
    # 1. 访问登录页面
    url_login = 'http://8.141.14.188:8080/zentao/user-login.html'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    }
    session.get(url_login, headers=headers)
    time.sleep(0.5)
    
    # 2. 获取rand
    url_rand = 'http://8.141.14.188:8080/zentao/user-refreshRandom.html'
    headers_rand = {
        'X-Requested-With': 'XMLHttpRequest',
        'Referer': 'http://8.141.14.188:8080/zentao/user-login.html',
    }
    res_rand = session.get(url_rand, headers=headers_rand)
    rand_value = res_rand.text.strip()
    
    # 3. 加密密码
    e = ExecJS()
    step1 = e.get_encrypt_password('md5', password)
    encrypted_password = e.get_encrypt_password('md5', step1 + rand_value)
    
    # 4. 提交登录
    data = {
        'account': account,
        'password': encrypted_password,
        'passwordStrength': '1',
        'referer': '/zentao/',
        'verifyRand': rand_value,
        'keepLogin': '0',
        'captcha': ''
    }
    
    headers_login = {
        'Referer': 'http://8.141.14.188:8080/zentao/user-login.html',
        'X-Requested-With': 'XMLHttpRequest',
        'Content-Type': 'application/x-www-form-urlencoded',
    }
    
    res = session.post(url_login, data=data, headers=headers_login)
    return res.json()

# 测试不同的账号密码组合
test_accounts = [
    ('admin', '123456'),
    ('admin', 'admin'),
    ('admin', 'admin123'),
    ('admin', '12345678'),
    ('admin', 'password'),
    ('admin', 'Wxh23456'),
    ('demo', '123456'),
    ('test', '123456'),
]

print("开始测试不同的账号密码组合...\n")
for account, password in test_accounts:
    print(f"测试账号：{account}, 密码：{password}")
    try:
        result = test_login(account, password)
        if result.get('result') == 'success':
            print(f"  ✓ 登录成功！")
            break
        else:
            message = result.get('message', '')
            if '还有' in message and '次机会' in message:
                print(f"  ⚠ 密码错误 - {message}")
            else:
                print(f"  ✗ 失败 - {message}")
    except Exception as e:
        print(f"  × 异常：{e}")
    time.sleep(1)  # 避免触发频率限制
    
print("\n测试完成")
