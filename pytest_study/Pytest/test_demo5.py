# 只能在类的外部使用的前置后置函数

def setup_module():
    print("setup_module：执行了")

def teardown_module():
    print("teardown_module：执行了")

def setup_function():
    print("setup_function：执行了")

def teardown_function():
    print("teardown_function：执行了")

def test_case01():
    '''验证1+1=2'''
    num = 1 + 1
    assert num == 2, "断言失败：1+1不等于2"

def test_case02():
    '''验证1+2=3'''
    num = 1 + 2
    assert num == 3, "断言失败：1+2不等于3"