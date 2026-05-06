path = 'test2.txt'
# 文件的简单写入
#1 打开文件
f = open(path, mode='w', encoding='utf-8')
#2 写入内容
f.write('你好 world!')
#3 关闭文件
f.close()

#with写入文件
with open(path, mode='w', encoding='utf-8') as f:
    f.write('你好 世界!')