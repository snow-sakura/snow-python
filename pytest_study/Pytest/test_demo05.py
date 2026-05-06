import pytest


#1、单fixture单值
user = ["user1","user2"]
@pytest.mark.parametrize('indirect_demo01',user,indirect=True)
def test_one_param(indirect_demo01):
    print("测试方法的用户名是：{}".format(indirect_demo01))


#2、单fixture多值
userinfo = [{"user": "张三","password":"123"},{"user": "李四","password":"456"}]
@pytest.mark.parametrize('indirect_demo02',userinfo,indirect=True)
def test_one_param(indirect_demo02):
    print("测试方法的用户名是：{}".format(indirect_demo02['user']))
    print("测试方法的用户密码是：{}".format(indirect_demo02['password']))

#3、多fixture单值
usermsg = [("张三","123"),("李四","456")]

@pytest.mark.parametrize('indirect_demo03,indirect_demo04',usermsg,indirect=True)
def test_one_param(indirect_demo03,indirect_demo04):
    print("这是测试用例")
    print(indirect_demo03,indirect_demo04)

#4、叠加使用
users = ["张三","李四"]
password = ["123","456"]
@pytest.mark.parametrize('indirect_demo03',users,indirect=True)
@pytest.mark.parametrize('indirect_demo04',password,indirect=True)
def test_demo4(indirect_demo03,indirect_demo04):
    print("这是测试用例")
    print(indirect_demo03,indirect_demo04)

# 使用ids
usermsg = [("张三","123"),("李四","456")]
@pytest.mark.parametrize('arg',usermsg,ids=['one','two'])
def test_demo(arg):
    print("用户数据：{}".format(arg))





















