import pytest


class TestCase():

    def test_01(self):
        '''case one start'''
        print('----case one start----')

    @pytest.mark.repeat(3)
    def test_02(self):
        '''case two start'''
        print('----case two start----')

## pytest --count=3 --repeat-scope=class test_repeatdemo.py 类中命令行重复运行的次数
## pytest -v --count=3 --repeat-scope=class .\test_repeatdemo.py

## pytest --count=3 --repeat-scope=function test_repeatdemo.py 函数中命令行重复运行的次数
## pytest -v --count=3 --repeat-scope=function .\test_repeatdemo.py