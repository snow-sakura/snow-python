 #封装的实际应用
 # 传统步骤
 # 1、输入用户名
 # 2、输入密码
 # 3、点击登录按钮
# user = 'xiaomi'
# password = '123456'
# print("请输入用户名：{}".format(user))
# print("请输入密码：{}".format(password))
# print("点击登录按钮")

# 封装步骤
# user = 'xiaohua'
# password = '123456'
# print("请输入用户名：{}".format(user))
# print("请输入密码：{}".format(password))
# print("点击登录按钮")

from login import Login

lg = Login() #实例化
lg.user_login("xiaomi", "123456")
lg.user_login("xiaohua", "123456")
lg.user_login("xiaoming", "123456")