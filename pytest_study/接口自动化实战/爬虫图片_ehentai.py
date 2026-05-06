"""
简单的图片爬虫 - 使用 requests 爬取 e-hentai 网站图片
"""
import requests
from lxml import etree
import os
import time
import random

# 创建保存图片的文件夹
if not os.path.exists('./pciture_ehentai'):
    os.mkdir('./pciture_ehentai')

# 目标网站 URL（画廊页面）
# 注意：需要替换成实际的画廊 URL
gallery_url = 'https://e-hentai.org/g/3836781/1234567/'

# 设置请求头（模拟真实浏览器）
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'Connection': 'keep-alive',
}

# 使用 Session 保持会话
session = requests.Session()

print("=" * 60)
print("简单的图片爬虫 - e-hentai")
print("=" * 60)
print(f"\n第 1 步 - 访问画廊页面：{gallery_url}")

try:
    res = session.get(gallery_url, headers=headers, timeout=10)
    res.encoding = 'utf-8'
    print(f"状态码：{res.status_code}")
    
    # 调试：保存返回的 HTML 查看
    with open('debug_page.html', 'w', encoding='utf-8') as f:
        f.write(res.text)
    print(f"页面已保存到：debug_page.html (大小：{len(res.text)} bytes)")
    
    # 解析 HTML
    print("\n第 2 步 - 解析页面提取图片链接...")
    tree = etree.HTML(res.text)
    
    # 定位图片链接（根据截图中的结构）
    # 在 id="gdt" 的 div 中查找所有 a 标签
    a_list = tree.xpath('//div[@id="gdt"]//a')
    print(f"找到 {len(a_list)} 张图片链接")
    
    # 如果没有找到，尝试其他可能的 XPath
    if len(a_list) == 0:
        print("\n尝试其他 XPath 定位...")
        # 尝试直接查找所有包含 /s/ 的链接（图片链接特征）
        all_links = tree.xpath('//a[contains(@href, "/s/")]')
        print(f"找到 {len(all_links)} 个包含 '/s/' 的链接")
        
        if len(all_links) > 0:
            a_list = all_links
            print("✓ 使用备用方案找到图片链接")
    
    if len(a_list) == 0:
        print("⚠ 未找到图片链接，请检查：")
        print("  1. URL 是否正确")
        print("  2. 网站是否需要登录")
        print("  3. 页面结构是否已改变")
    
    print("\n第 3 步 - 开始下载图片...\n")
    for i, a_tag in enumerate(a_list, 1):
        try:
            # 获取图片详情页 URL
            img_detail_url = a_tag.get('href')
            
            # 获取图片标题（从 title 属性或内部 div）
            title_div = a_tag.xpath('.//div[@title]')
            if title_div:
                img_title = title_div[0].get('title')
            else:
                img_title = f'image_{i}'
            
            print(f"[{i}/{len(a_list)}] 访问详情页：{img_title}")
            
            # 访问图片详情页获取真实图片 URL
            detail_res = session.get(img_detail_url, headers=headers, timeout=10)
            detail_tree = etree.HTML(detail_res.text)
            
            # 查找真实图片 URL（通常在 img 标签中，id="img"）
            img_tags = detail_tree.xpath('//img[@id="img"]')
            if img_tags:
                img_url = img_tags[0].get('src')
                print(f"    真实图片 URL: {img_url}")
                
                # 下载图片
                time.sleep(random.uniform(0.5, 1.5))  # 随机延迟
                img_res = session.get(img_url, headers=headers, timeout=15)
                
                # 验证并保存图片
                if img_res.content.startswith(b'\xff\xd8\xff'):  # JPG
                    img_name = f"{i:03d}_{img_title}.jpg"
                    # 清理文件名中的非法字符
                    img_name = img_name.replace(':', '_').replace('/', '_').replace('\\', '_')
                    
                    with open('./pciture_ehentai/' + img_name, 'wb') as f:
                        f.write(img_res.content)
                    print(f"    ✓ JPG 下载成功 (大小：{len(img_res.content)} bytes)")
                    
                elif img_res.content.startswith(b'\x89PNG'):
                    img_name = f"{i:03d}_{img_title}.png"
                    img_name = img_name.replace(':', '_').replace('/', '_').replace('\\', '_')
                    
                    with open('./pciture_ehentai/' + img_name, 'wb') as f:
                        f.write(img_res.content)
                    print(f"    ✓ PNG 下载成功")
                else:
                    print(f"    ✗ 失败：不是有效的图片，文件头：{img_res.content[:30]}")
            else:
                print(f"    ✗ 未找到图片 URL")
                
        except Exception as e:
            print(f"    ✗ 下载出错：{e}")
            continue
    
    print("\n" + "=" * 60)
    print("所有图片下载完成！")
    print("=" * 60)
    
except Exception as e:
    print(f"访问失败：{e}")
