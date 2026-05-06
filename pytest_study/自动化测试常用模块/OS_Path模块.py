## os路径处理
import os
## 获取上一级目录
last_dir = os.path.pardir
print(last_dir)

## 获取绝对路径
currnet_dir = os.path.abspath(__file__)
print(currnet_dir)

## 获取文件的上一层路径
last_file = os.getcwd()
print(last_file)
last_dir = os.path.dirname(currnet_dir)
print(last_dir)

## 文件夹和文件名分割
print(os.path.split(currnet_dir))

## 拼接目录和文件名
print(os.path.join(last_dir, 'test.txt'))

## 遍历文件夹的所有目录与文件
for dirpath, dirnames, filenames in os.walk(last_dir):
    print(dirpath)
    print(dirnames)
    print(filenames)
