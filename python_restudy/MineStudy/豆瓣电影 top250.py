# -*- coding: utf-8 -*-
#爬取豆瓣电影 top250 榜单


#https://movie.douban.com/top250

import requests
import urllib3
from lxml import etree
from urllib3.exceptions import InsecureRequestWarning
import openpyxl
import os

# 禁用 SSL 证书验证警告，因为 requests 请求时设置了 verify=False
urllib3.disable_warnings(InsecureRequestWarning)

def fetch_top250():
    url = 'https://movie.douban.com/top250'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}

    all_movies = []
    for start in range(0, 250, 25):
        params = {'start': start}
        response = requests.get(url, headers=headers, params=params, verify=False)
        html = response.text
        tree = etree.HTML(html)
        movie_list = tree.xpath('//div[@class="item"]')
        for movie in movie_list:
            # movie 是 item div，需要先找到 hd div
            hd_div = movie.xpath('.//div[@class="hd"]')[0]
            
            # 获取电影链接（从 hd div 下的 a 标签）
            link = hd_div.xpath('./a/@href')[0]
            
            # 获取所有 span 元素
            spans = hd_div.xpath('.//span[@class="title"]/text()')
            other_span = hd_div.xpath('.//span[@class="other"]/text()')
            
            # 提取播放状态
            playable = hd_div.xpath('.//span[@class="playable"]/text()')
            playable_text = playable[0] if len(playable) > 0 else ''
            
            # 提取中文名称（第一个 title）
            chinese_name = spans[0] if len(spans) > 0 else ''
            # 提取英文名称（第二个 title，如果存在）
            english_name = spans[1] if len(spans) > 1 else ''
            # 提取其他名称
            other_name = other_span[0] if len(other_span) > 0 else ''
            
            movie_name = f'{chinese_name} {english_name} {other_name}'.strip()
            all_movies.append({
                'name': movie_name,
                'link': link,
                'playable': playable_text
            })
            print(f'{movie_name} | 链接：{link} | {playable_text}')
    
    # 保存到 Excel 文件
    save_to_excel(all_movies)
    return all_movies

def save_to_excel(movies):
    """将电影数据保存到 Excel 文件"""
    # 创建目录（如果不存在）
    dir_path = 'movies'
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)
        print(f'创建目录：{dir_path}')
    
    # 创建 Excel 工作簿
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = '豆瓣电影 Top250'
    
    # 设置表头
    headers = ['序号', '电影名称', '链接', '播放状态']
    ws.append(headers)
    
    # 设置列宽
    ws.column_dimensions['A'].width = 8
    ws.column_dimensions['B'].width = 80
    ws.column_dimensions['C'].width = 50
    ws.column_dimensions['D'].width = 15
    
    # 添加数据
    for idx, movie in enumerate(movies, 1):
        ws.append([
            idx,
            movie['name'],
            movie['link'],
            movie['playable']
        ])
    
    # 保存文件
    file_path = os.path.join(dir_path, '电影 TOP250.xlsx')
    wb.save(file_path)
    print(f'\n数据已保存到：{file_path}')
    print(f'共计 {len(movies)} 部电影')

if __name__ == '__main__':
    fetch_top250()
