# 字符串的常用函数
# 计算字符串的长度
# str1 = 'hello world!'
# print(len(str1))
# # 统计字符串中某个字符出现的次数
# print(str1.count('l'))
# # 第一个字符大写，其他字符小写:capitalize()
# print(str1.capitalize())
# 全部变小写：casefold()
# str2 = 'HELLO WORLD!'
# print(str2.casefold())

# 字符串替换：replace()
# print(str1.replace('l', 'L'))
#
# # 字符串分割：split()
# print(str1.split(' ')) # 以空格分割字符串
# print(str1.split('l')) # 以l分割字符串

# # 所有字符大写:upper()
# print(str1.upper())
# # 所有字符小写:lower()
# print(str1.lower())
# # 删除字符串头尾指定的字符（默认空格）:strip()
# print(str1.strip('!'))
# # 删除字符串头尾指定的字符（默认空格）:lstrip()
# print(str1.lstrip('h'))
# # 删除字符串头尾指定的字符（默认空格）:rstrip()
# print(str1.rstrip('!'))
# # 找到字符串中第一个匹配项的索引位置:find()
# print(str1.find('l'))
# # 找到字符串中第一个匹配项的索引位置:index()
# print(str1.index('l'))
# # 判断字符串是否以指定的字符串开头:startswith()
# print(str1.startswith('h'))
# # 判断字符串是否以指定的字符串结尾:endswith()
# print(str1.endswith('!'))
# # 统计字符串出现的次数:count()
# print(str1.count('l'))
# # 替换字符串:replace()
# print(str1.replace('l', 'L'))
# # 拆分字符串:split()
# print(str1.split(' '))
# # 检测字符串是否只由数字组成:isdigit()
# print('123'.isdigit())
# # 检测字符串是否只由字母组成:isalpha()
# print('abc'.isalpha())
# # 检测字符串是否只由数字和字母组成:isalnum()
# print('abc123'.isalnum())
# # 检测字符串是否只由空格组成:isspace()
# print(' '.isspace())
# # 检测字符串是否只由大写组成:isupper()
# print('ABC'.isupper())
# # 检测字符串是否只由小写组成:islower()
# print('abc'.islower())
# # 检测字符串是否只由标题组成:istitle()
# print('Hello World'.istitle())

a = 'asdw'
b = 'sd'

s = a[1:3]
print(s)