# 猜拳游戏
import random
# 1、从控制台输入要出圈，1石头2剪刀3布
palyer = int(input("请输入要出的拳：1石头2剪刀3布:" ))

# 2、电脑出拳
computer = random.randint(1, 3)

# 3、判断玩家和电脑的拳，并打印结果
if (palyer==1 and computer==2) or (palyer==2 and computer==3) or (palyer==3 and computer==1):
    print("恭喜你，你赢了")
elif palyer == computer:
    print("平局")
else:
    print("恭喜你，你输了")
