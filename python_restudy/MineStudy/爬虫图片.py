import requests
from lxml import etree
import os

if not os.path.exists('./pciture'):
    os.mkdir('pciture')


url = 'https://pic.netbian.com/4kmeinv/'
header = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36'
}
res = requests.get(url,headers=header,verify= False)
res.encoding = 'gbk'
page_info = res.text

# 解析响应体内容 页面标签结构 xpath
tree = etree.HTML(page_info)
li_list = tree.xpath('//ul[@class="clearfix"]/li')
print(li_list)
for li in li_list:
    img_url = 'https://pic.netbian.com' + li.xpath('./a/img/@src')[0]
    img_name = li.xpath('./a/b/text()')[0]+'.jpg'
    res = requests.get(img_url,headers=header,verify= False).content
    with open('./pciture/'+img_name,'wb') as f:
        f.write(res)
        print('图片下载成功:',img_name)