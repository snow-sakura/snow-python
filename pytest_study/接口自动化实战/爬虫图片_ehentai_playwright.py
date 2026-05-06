"""
使用 Playwright 爬取 e-hentai 画廊图片
"""
from playwright.sync_api import sync_playwright
import os
import time
import re

# 保存图片的文件夹
save_folder = './picture_ehentai'
if not os.path.exists(save_folder):
    os.mkdir(save_folder)

# 目标画廊 URL
gallery_url = 'https://e-hentai.org/g/3836781/c1baa8d35c/'

print("=" * 60)
print("Playwright e-hentai 图片爬虫")
print("=" * 60)

with sync_playwright() as p:
    # 启动浏览器（有头模式，可以看到操作过程）
    print("\n第 1 步 - 启动浏览器...")
    browser = p.chromium.launch(headless=False)
    
    # 创建浏览器上下文
    context = browser.new_context(
        user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        viewport={'width': 1920, 'height': 1080}
    )
    
    # 创建页面
    page = context.new_page()
    
    # 访问画廊页面
    print(f"第 2 步 - 访问画廊：{gallery_url}")
    page.goto(gallery_url, wait_until='networkidle')
    time.sleep(2)  # 等待页面完全加载
    
    # 查找所有图片链接
    print("\n第 3 步 - 查找图片链接...")
    
    # 使用 JavaScript 获取所有图片链接
    image_links = page.evaluate('''() => {
        const links = [];
        // 查找 id="gdt" 的 div 中的所有 a 标签
        const gdt = document.getElementById('gdt');
        if (gdt) {
            const anchors = gdt.querySelectorAll('a');
            anchors.forEach(a => {
                const href = a.getAttribute('href');
                const titleDiv = a.querySelector('div[title]');
                const title = titleDiv ? titleDiv.getAttribute('title') : '';
                if (href && href.includes('/s/')) {
                    links.push({ href, title });
                }
            });
        }
        return links;
    }''')
    
    print(f"找到 {len(image_links)} 张图片链接")
    
    if len(image_links) == 0:
        print("⚠ 未找到图片链接，可能原因：")
        print("  1. 页面需要登录")
        print("  2. 页面结构已改变")
        print("  3. 被反爬机制拦截")
    else:
        print("\n第 4 步 - 开始下载图片...\n")
        
        for i, img_info in enumerate(image_links, 1):
            try:
                img_title = img_info['title']
                img_detail_url = img_info['href']
                
                print(f"[{i}/{len(image_links)}] 下载：{img_title}")
                
                # 访问图片详情页
                page.goto(img_detail_url, wait_until='networkidle')
                time.sleep(1)
                
                # 获取真实图片 URL
                img_element = page.locator('#img')
                if img_element.count() > 0:
                    img_url = img_element.get_attribute('src')
                    print(f"    真实图片 URL: {img_url}")
                    
                    # 直接访问图片 URL 并下载
                    try:
                        img_response = page.request.get(img_url, timeout=15000)
                        if img_response.ok:
                            img_data = img_response.body()
                                                
                            # 清理文件名
                            clean_title = re.sub(r'[\\/:*?"<>|]', '_', img_title)
                            file_extension = img_url.split('.')[-1].split('?')[0]
                            img_name = f"{i:03d}_{clean_title}.{file_extension}"
                                                
                            # 保存图片
                            with open(os.path.join(save_folder, img_name), 'wb') as f:
                                f.write(img_data)
                                                
                            print(f"    ✓ 下载成功 (大小：{len(img_data)} bytes)")
                        else:
                            print(f"    ✗ 下载失败：{img_response.status}")
                    except Exception as req_error:
                        print(f"    ⚠ 请求超时，跳过：{str(req_error)[:50]}")
                else:
                    print(f"    ✗ 未找到图片元素")
                
                time.sleep(0.5)  # 延迟避免请求过快
                
            except Exception as e:
                print(f"    ✗ 下载出错：{e}")
                continue
    
    print("\n" + "=" * 60)
    print("所有图片下载完成！")
    print(f"图片保存位置：{os.path.abspath(save_folder)}")
    print("=" * 60)
    
    # 关闭浏览器
    browser.close()
