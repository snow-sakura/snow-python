# 字符串的格式化
name = '张三'
age = 18
#%格式化字符串 %s表示字符串 %d表示整数 %f表示浮点数
s1 = '我的名字是：%s，我的年龄是：%d' % (name, age)
print(s1)
#format( )方法格式化字符串
s2 = '我的名字是：{}，我的年龄是：{}'
s3 = s2.format(name, age)
print(s3)
# print('我叫%s,今年%d岁' % (name, age))
# print('我叫{},今年{}岁'.format(name, age))
# print(f'我叫{name},今年{age}岁')
# print('我叫{0},今年{1}岁'.format(name, age))
# print('我叫{name},今年{age}岁'.format(name=name, age=age))
# print('我叫{name},今年{age}岁'.format(**{'name': name, 'age': age}))
# print('我叫{name},今年{age}岁'.format(**locals()))