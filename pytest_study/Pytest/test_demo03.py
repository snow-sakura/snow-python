import pytest


class TestCase():

    test_data = [{"usnername":"user1","password":"pwd1"},{"usnername":"user2","password":"pwd2"},
                 {"usnername":"user3","password":"pwd3"},{"usnername":"user4","password":"pwd4"}]

    @pytest.mark.parametrize('case_data',test_data)
    def test_login(self,case_data):
        '''登录用例'''
        print("请输入用户名:{}".format(case_data['usnername']))
        print("请输入密码:{}".format(case_data['password']))
        assert 1 == 1