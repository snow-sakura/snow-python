# Python基础知识体系

## 一、Python 入门基础

### 1.1 第一个 Python 程序
- **print() 函数**: 输出内容到控制台
```python
print("hello world!")
```

### 1.2 注释
- **单行注释**: 使用 `#`
- **多行注释**: 使用三引号 `''' '''` 或 `""" """`

---

## 二、Python数据类型

### 2.1 数值类型 (Number)

#### 整型 (int)
- 整数类型，可正可负
```python
age = 18
count = -10
```

#### 浮点型 (float)
- 带小数点的数字
```python
pi = 3.14
price = 99.99
```

#### 复数 (complex)
- 由实部和虚部组成
```python
c = 1 + 2j
```

#### 布尔型 (bool)
- True 和 False
```python
is_valid = True
is_error = False
```

### 2.2 字符串类型 (String)

#### 字符串的定义
```python
str1 = 'hello world!'          # 单引号
str2 = "hello world!"          # 双引号
str3 = '''                     # 三引号（支持多行）
hello world!
学习 python！
'''
```

#### 字符串的拼接
```python
str1 = 'hello'
str2 = 'world'
result = str1 + str2           # 直接拼接
result2 = str1 * 3             # 重复拼接
```

#### 字符串的切片（索引访问）
```python
str1 = 'hello world!'
str1[0]         # 获取单个字符 'h'
str1[0:5]       # 切片 'hello'
str1[0:]        # 从索引 0 到最后
str1[:5]        # 从开始到索引 5
str1[-1]        # 倒数第一个字符
str1[::-1]      # 字符串反转
str1[::2]       # 步长为 2 的切片
```

#### 字符串的格式化
```python
name = '张三'
age = 18

# %格式化
s1 = '我的名字是：%s，我的年龄是：%d' % (name, age)

# format() 方法
s2 = '我的名字是：{}，我的年龄是：{}'.format(name, age)
s3 = '我叫{0},今年{1}岁'.format(name, age)
s4 = '我叫{name},今年{age}岁'.format(name=name, age=age)

# f-string (推荐)
s5 = f'我叫{name},今年{age}岁'
```

#### 字符串常用函数
```python
str1 = 'hello world!'
len(str1)                    # 计算字符串长度
str1.count('l')              # 统计字符出现次数
str1.capitalize()            # 首字母大写
str1.upper()                 # 全部大写
str1.lower()                 # 全部小写
str1.replace('l', 'L')       # 替换字符
str1.split(' ')              # 分割字符串
str1.strip()                 # 去除首尾空格
str1.find('l')               # 查找字符索引
str1.index('l')              # 查找字符索引（不存在会报错）
str1.startswith('h')         # 判断是否以某字符串开头
str1.endswith('!')           # 判断是否以某字符串结尾
str1.isdigit()               # 判断是否只由数字组成
str1.isalpha()               # 判断是否只由字母组成
str1.isalnum()               # 判断是否只由数字和字母组成
str1.isspace()               # 判断是否只由空格组成
```

### 2.3 列表类型 (List)

#### 列表的定义
```python
list1 = [1, 2, 3, 4, 5]              # 数字列表
list2 = ["hello", "world", "!"]     # 字符串列表
list3 = [1, "hello", 3.14, [1, 2, 3]]  # 混合类型和嵌套
```

#### 列表的访问和切片
```python
list1[0]              # 访问单个元素
list1[0:3]            # 切片
list1[0:]             # 从索引 0 到最后
list1[:3]             # 从开始到索引 3
list1[-1]             # 倒数第一个元素
list1[::-1]           # 列表反转
```

#### 列表的基本操作
```python
# 新增
list1.append(4)                    # 在末尾添加元素
list1.insert(0, 'a')               # 在指定位置插入元素

# 删除
del list1[0]                       # 删除指定索引元素
list1.remove(3)                    # 删除指定值的元素
list1.pop()                        # 删除最后一个元素
list1.pop(0)                       # 删除指定索引元素
list1.clear()                      # 清空列表

# 修改
list1[0] = 10                      # 修改指定位置的值

# 查询
list1.index(3)                     # 获取值的索引
list1.count(3)                     # 统计值出现的次数
len(list1)                         # 列表长度
3 in list1                         # 判断元素是否在列表中
```

#### 列表的排序和反转
```python
list1 = [3, 2, 1, 5, 4]
list1.sort()                       # 升序排序
list1.sort(reverse=True)           # 降序排序
list1.reverse()                    # 列表反转
sorted(list1)                      # 返回新列表，不改变原列表
```

#### 列表的拼接
```python
list1 = ['a', 'b', 'c']
result = ' '.join(list1)           # 用空格连接列表元素为字符串
```

### 2.4 元组类型 (Tuple)

#### 元组的定义
```python
tuple1 = (1, 2, 3, 4, 5)
tuple2 = ("hello", "world", "!")
tuple3 = (1, "hello", 3.14, [1, 2, 3])  # 可包含不同类型
```

#### 元组的特性
- **不可变性**: 元组一旦创建就不能修改
- 可以访问、切片、统计
```python
tuple1[0]              # 访问元素
tuple1[0:3]            # 切片
tuple1.index(3)        # 获取索引
tuple1.count(3)        # 统计次数
len(tuple1)            # 长度
```

### 2.5 集合类型 (Set)

#### 集合的定义
```python
set1 = {1, 2, 3, 4, 5}
set2 = {"hello", "world", "!"}
set3 = set()           # 空集合
```

#### 集合的特性
- **无序性**: 元素没有固定顺序
- **不重复性**: 元素不能重复

#### 集合的操作
```python
set1.add(6)                        # 添加元素
set1.remove(6)                     # 删除元素
set1.discard(6)                    # 删除元素（不存在不报错）
set1.pop()                         # 随机删除一个元素
set1.clear()                       # 清空集合

# 集合运算
set1.union(set2)                   # 并集
set1.intersection(set2)            # 交集
set1.difference(set2)              # 差集
set1.symmetric_difference(set2)    # 对称差集
```

### 2.6 字典类型 (Dictionary)

#### 字典的定义
```python
dict1 = {}                                      # 空字典
dict2 = {"name": "张三", "age": 20, "gender": "男"}  # 键值对
```

#### 字典的基本操作
```python
# 新增
dict1["address"] = "北京市"                # 直接赋值
dict1.setdefault("job", "teacher")         # 设置默认值
dict1.update({"job": "teacher"})           # 批量更新

# 删除
del dict1["age"]                           # 删除键值对
dict1.pop("gender")                        # 弹出指定键的值
dict1.popitem()                            # 删除最后一个键值对
dict1.clear()                              # 清空字典

# 修改
dict1["name"] = "李四"                     # 直接修改
dict1.update({"name": "王五"})            # 批量更新

# 查询
dict1.keys()                               # 获取所有键
dict1.values()                             # 获取所有值
dict1.items()                              # 获取所有键值对
dict1["name"]                              # 获取指定键的值
dict1.get("name", "默认值")               # 安全获取（不存在返回默认值）
len(dict1)                                 # 字典长度
```

---

## 三、流程控制语句

### 3.1 条件判断语句

#### if 语句
```python
age = 16
if age < 18:
    print("你还未成年")
```

#### if-else 语句
```python
age = 19
if age < 18:
    print("你还未成年")
else:
    print("你已经成年")
```

#### if-elif-else 语句
```python
age = 65
if age < 18:
    print("你还未成年")
elif age < 65:
    print("你已经成年")
elif age >= 65:
    print("你已经老了")
else:
    print("你输入的数字有误")
```

### 3.2 循环语句

#### for 循环
```python
# 遍历字符串
for char in 'hello':
    print(char)

# 遍历列表
for item in ['apple', 'banana', 'dog']:
    print(item)

# 获取索引和值
for i, v in enumerate(['a', 'b', 'c']):
    print(f'索引:{i}, 值:{v}')

# range() 函数
for i in range(0, 11, 2):     # 从 0 到 10，步长为 2
    print(i)

# 九九乘法表
for i in range(1, 10):
    for j in range(1, i+1):
        print(f'{i}*{j}={i*j}', end=" ")
    print()
```

#### while 循环
```python
# 基本 while 循环
i = 1
while i <= 10:
    print(i)
    i += 1

# while-else
number = 10
while number <= 10:
    print(number)
    number += 1
else:
    print("数字太大了")

# break 语句（跳出循环）
while number <= 10:
    if number == 5:
        break
    print(number)
    number += 1

# continue 语句（跳过本次循环）
while number <= 10:
    if number == 5:
        number += 1
        continue
    print(number)
    number += 1
```

---

## 四、函数

### 4.1 函数的定义和调用
```python
def print_hello():
    print('hello world!')
    return 'aaa'

# 调用函数
print_hello()
```

### 4.2 函数的参数

#### 位置参数
```python
def say_hello(name, age, home):
    print(f"大家好，我是{name}，我今年{age}岁了，来自{home}")

say_hello("张三", 18, "北京")  # 参数位置必须对应
```

#### 关键字参数
```python
def say_hello(name, age, home):
    print(f"大家好，我是{name}，我今年{age}岁了，来自{home}")

say_hello(name="张三", age=18, home="北京")  # 使用参数名传参
```

#### 默认参数
```python
def say_hello(name, age, home="北京"):
    print(f"大家好，我是{name}，我今年{age}岁了，来自{home}")

say_hello("张三", 18)  # home 使用默认值
```

#### 可变参数
```python
# *args - 接收多个位置参数（元组）
def func(*names):
    for name in names:
        print(name)

func("王五", "赵六", "李四")

# **kwargs - 接收多个关键字参数（字典）
def func(**info):
    for value in info.values():
        print(value)

func(name1="王五", name2="赵六", name3="李四")
```

### 4.3 函数的返回值
```python
def add_number(a, b):
    c = a + b
    d = c + 1
    e = d + 1
    return c, d, e  # 返回多个值（实际是元组）

res = add_number(1, 2)
print(res)  # (3, 4, 5)

# 解包返回值
c, d, e = add_number(1, 2)
print(c, d, e)  # 3 4 5
```

### 4.4 变量的作用域

#### 局部变量
```python
def demo1():
    var = '变量 1'  # 局部变量
    print(f"函数内部：{var}")

demo1()
# print(var)  # 报错，局部变量外部无法访问
```

#### 全局变量
```python
var = '变量 2'  # 全局变量

def demo2():
    print(f"函数内部：{var}")

demo2()
print(f"函数外部：{var}")
```

#### global 关键字
```python
def demo3():
    global var3  # 声明为全局变量
    var3 = '变量 3'
    print(f"函数内部：{var3}")

demo3()
print(f"函数外部：{var3}")  # 可以访问
```

### 4.5 lambda匿名函数
```python
# 普通函数
def add(a, b):
    return a + b

# lambda 函数
lambda_func = lambda a, b: a + b

print(add(1, 2))           # 3
print(lambda_func(1, 2))   # 3
```

---

## 五、模块导入

### 5.1 模块的导入方式
```python
# 方式一：导入整个模块
import 模块的导入
模块的导入.my_function('Hello World')

# 方式二：从模块导入特定函数
from 模块的导入 import my_function
my_function('Hello World')

# 方式三：导入模块所有内容
from 模块的导入 import *
my_function('Hello World')

# 方式四：给模块起别名
import 模块的导入 as m
m.my_function('Hello World')
```

### 5.2 __name__属性
```python
# mainmodel.py
def demo():
    print(__name__)

if __name__ == '__main__':
    demo()
```

---

## 六、文件操作

### 6.1 文件的读取
```python
# 方式一：传统方式
f = open('test.txt', mode='r', encoding='utf-8')
content = f.read()           # 读取全部内容
f.close()

# 按行读取
f = open('test.txt', mode='r', encoding='utf-8')
line = f.readline()          # 读取一行
lines = f.readlines()        # 读取所有行（返回列表）
f.close()

# 方式二：with 语句（推荐）
with open('test.txt', mode='r', encoding='utf-8') as f:
    content = f.read()

# 循环读取每一行
with open('test.txt', mode='r', encoding='utf-8') as f:
    for line in f:
        print(line.strip())  # strip() 去除两端空白
```

### 6.2 文件的写入
```python
# 方式一：传统方式
f = open('test2.txt', mode='w', encoding='utf-8')
f.write('你好 world!')
f.close()

# 方式二：with 语句（推荐）
with open('test2.txt', mode='w', encoding='utf-8') as f:
    f.write('你好 世界!')
```

### 6.3 CSV文件操作

#### CSV文件读取
```python
import csv

with open('file.csv') as f:
    csv_reader = csv.reader(f)
    headers = next(csv_reader)  # 获取表头
    print(headers)
    for row in csv_reader:
        print(row)
```

#### CSV文件写入
```python
import csv

list1 = [[1, 2, 3], [2, 3, 4], [3, 4, 5]]
with open('list.csv', mode='w', encoding='utf-8', newline='') as f:
    csv_writer = csv.writer(f, delimiter='*')
    for row in list1:
        csv_writer.writerow(row)
```

---

## 七、异常处理

### 7.1 try-except 语句
```python
try:
    print(1/0)
except ZeroDivisionError as e:
    print(e)
```

### 7.2 自定义异常
```python
class MyCustomError(BaseException):
    def __init__(self, message):
        super().__init__(message)
        self.message = message

    def __str__(self):
        return self.message + '!!!'

try:
    raise MyCustomError('自定义异常')
except MyCustomError as e:
    print(e)
```

### 7.3 assert断言
```python
num = int(input('请输入数字 1-9 的整数：'))
assert num >= 1 and num <= 9, '输入的数字有误'
```

---

## 八、实战案例

### 8.1 猜数字游戏
```python
import random

num = random.randint(1, 100)
while True:
    number = int(input("请输入数字："))
    if number > num:
        print("数字太大了")
    elif number < num:
        print("数字太小了")
    else:
        print("恭喜你猜对了")
        break
```

### 8.2 猜拳游戏
```python
import random

player = int(input("请输入要出的拳：1 石头 2 剪刀 3 布:" ))
computer = random.randint(1, 3)

if (player==1 and computer==2) or (player==2 and computer==3) or (player==3 and computer==1):
    print("恭喜你，你赢了")
elif player == computer:
    print("平局")
else:
    print("恭喜你，你输了")
```

---

## 九、练习题

### 9.1 数据类型练习
1. 定义一个整数变量 a，赋值为 10；定义一个浮点数变量 b，赋值为 3.14；
2. 定义一个字符串变量 c，赋值为"Hello World"；
3. 定义一个列表变量 d，包含元素 1、2、3；
4. 定义一个元组变量 e，包含元素'a'、'b'、'c'；
5. 定义一个集合变量 f，包含元素 1、2、3；
6. 定义一个字典变量 g，包含键值对'name':'Alice'、'age':30。

```python
# 答案示例
a = 10
b = 3.14
c = "Hello World"
d = [1, 2, 3]
e = ('a', 'b', 'c')
f = {1, 2, 3}
g = {'name': 'Alice', 'age': 30}
```

### 9.2 综合练习
1. 实现一个函数，接收两个数字作为参数，返回它们的和、差、积、商
2. 实现一个函数，判断一个年份是否为闰年
3. 实现一个函数，计算列表中所有偶数的和
4. 实现一个函数，将字符串中的每个单词首字母大写
5. 实现一个函数，统计字符串中每个字符出现的次数
