import pytest
##   示例代码
def test_success():
    '''this test succeeds'''
    assert True

def test_failure():
    '''this test fails'''
    assert False

def  test_skip():
    '''this test is skipped'''
    pytest.skip('for a reason!')

# def test_error():
#     '''this test raises an error'''
#     1 / 0

def test_broken():
    '''this test is broken'''
    raise Exception('oops')

## 生成Allure测试报告
## 1、生成测试报告数据
## pytest -v .\test_demo01.py --alluredir ./result
## 2、生成测试报告页面
## - 生成离线测试报告 allure generate ./result -o ./report/ --clean
## - 生成在线测试报告 allure serve result #result是报告源文件目录

## 自定义logo