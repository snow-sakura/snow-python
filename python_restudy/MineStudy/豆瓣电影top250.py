#爬取豆瓣电影top250榜单


#https://movie.douban.com/top250

import requests
import urllib3
from lxml import etree
from urllib3.exceptions import InsecureRequestWarning
# 禁用 SSL 证书验证警告，因为 requests 请求时设置了 verify=False
urllib3.disable_warnings(InsecureRequestWarning)
url = 'https://movie.douban.com/top250'
header = {
    'Host': 'movie.douban.com',
    'Connection':'keep-alive',
    'Cache-Control': 'max-age=0',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Dest': 'document',
    'Accept-Encoding': 'gzip, deflate',  # 移除 br 和 zstd，requests 不支持
    'Accept-Language': 'zh-CN,zh;q=0.9'
}
response = requests.get(url, headers=header, verify=False)
# 获取完整页面内容，不要只截取 1000 字符
page_info = response.text

#获取所有页面的电影信息
print('开始获取所有页的页面信息')

# 豆瓣 Top250 共 10 页，每页 25 条
all_movies = []
for i in range(10):
    # 分页参数：start=0,25,50,...,225
    page_url = f'https://movie.douban.com/top250?start={i*25}&filter='
    print(f'正在爬取第 {i+1} 页：{page_url}')
    response = requests.get(page_url, headers=header, verify=False)
    page_info = response.text
    tree = etree.HTML(page_info)
    movie_list = tree.xpath('//div[@class="hd"]')
    for movie in movie_list:
        # 使用相对路径，从当前 movie 节点开始
        # 获取电影链接
        link = movie.xpath('.//div[@class="hd"]/a/@href')[0]

        # 获取所有 span 元素
        spans = movie.xpath('.//span[@class="title"]/text()')
        other_span = movie.xpath('.//span[@class="other"]/text()')

        # 提取播放状态
        playable = movie.xpath('.//span[@class="playable"]/text()')
        playable_text = playable[0] if len(playable) > 0 else ''

        # 提取中文名称（第一个 title）
        chinese_name = spans[0] if len(spans) > 0 else ''
        # 提取英文名称（第二个 title，如果存在）
        english_name = spans[1] if len(spans) > 1 else ''
        # 提取其他名称
        other_name = other_span[0] if len(other_span) > 0 else ''
        # 组合电影名称
        movie_name = f'{chinese_name} {english_name} {other_name}'.strip()
        all_movies.append({
            'name': movie_name,
            'link': link,
            'playable': playable_text
        })
        print(f'{movie_name} | 链接：{link} | {playable_text}'.encode('utf-8').decode('utf-8'))
    
    print(f'第 {i+1} 页完成，共 {len(movie_list)} 部电影\n')

print(f'\n爬取完成！总计 {len(all_movies)} 部电影')