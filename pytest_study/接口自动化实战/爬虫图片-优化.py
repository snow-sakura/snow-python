import requests
from lxml import etree
import os
import time
import random
import hashlib

if not os.path.exists('./img'):
    os.mkdir('img')

# 使用 Session 保持会话
session = requests.Session()

# 更真实的浏览器特征
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'Accept-Encoding': 'gzip, deflate',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
}

# 更新 cookies
cookies = {
    'Hm_lvt_1234567': str(int(time.time())),
}

url = 'https://pic.netbian.com/4kmeinv/'
print("第 1 步 - 访问主页...")
res = session.get(url, headers=headers, cookies=cookies, verify=False)
res.encoding = 'gbk'
print(f"状态码：{res.status_code}")

# 解析页面内容
print("\n第 2 步 - 解析页面提取图片链接...")
tree = etree.HTML(res.text)
li_list = tree.xpath('//ul[@class="clearfix"]/li')
print(f"找到 {len(li_list)} 张图片")

print("\n第 3 步 - 开始下载图片...\n")
for i, li in enumerate(li_list, 1):
    try:
        # 获取图片标题
        img_name_template = li.xpath('./a/b/text()')[0]

        # 从 img 标签获取 src 属性 (相对路径)
        img_src_relative = li.xpath('./a/img/@src')[0]

        # 拼接成完整 URL
        if img_src_relative.startswith('/'):
            img_url = 'https://pic.netbian.com' + img_src_relative
        else:
            img_url = 'https://pic.netbian.com/' + img_src_relative

        print(f"[{i}/{len(li_list)}] 下载：{img_name_template}")
        print(f"    图片 URL: {img_url}")

        # 添加随机延迟和指纹
        time.sleep(random.uniform(1.0, 3.0))

        # 模拟真实浏览器的行为
        headers['Referer'] = url
        headers['If-None-Match'] = hashlib.md5(str(time.time()).encode()).hexdigest()

        # 下载图片
        img_res = session.get(img_url, headers=headers, timeout=15)

        # 验证是否是真正的图片
        if img_res.content.startswith(b'\xff\xd8\xff'):  # JPG
            img_name = f"{img_name_template}.jpg"
            with open('./img/' + img_name, 'wb') as f:
                f.write(img_res.content)
            print(f"    ✓ JPG 下载成功 (大小：{len(img_res.content)} bytes)")
        elif img_res.content.startswith(b'\x89PNG'):
            img_name = f"{img_name_template}.png"
            with open('./img/' + img_name, 'wb') as f:
                f.write(img_res.content)
            print(f"    ✓ PNG 下载成功")
        else:
            print(f"    ✗ 失败：返回的不是图片，文件头：{img_res.content[:30]}")
            # 保存 HTML 用于调试
            debug_file = f"./img/debug_{i}.html"
            with open(debug_file, 'wb') as f:
                f.write(img_res.content)
            print(f"    已保存到：{debug_file}")

    except Exception as e:
        print(f"    ✗ 下载出错：{e}")
        continue

print("\n所有图片下载完成！")