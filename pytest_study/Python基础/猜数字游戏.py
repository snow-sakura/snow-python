# -*- coding: utf-8 -*-
# 猜数字游戏
num = 20
while True:
    number = int(input("请输入数字："))
    if number > num:
        print("数字太大了")
    elif number < num:
        print("数字太小了")
    else:
        print("恭喜你猜对了")
        break