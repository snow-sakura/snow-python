

class TestCase():

    def test_01(self,login):
        with open('./text01.txt','w',encoding='utf-8') as f:
            f.write(login)
        print('case-one run')

    def test_02(self, login):
        with open('./text02.txt', 'w', encoding='utf-8') as f:
            f.write(login)
        print('case-two run')

    def test_03(self, login):
        with open('./text03.txt', 'w', encoding='utf-8') as f:
            f.write(login)
        print('case-three run')

    def test_04(self, login):
        with open('./text04.txt', 'w', encoding='utf-8') as f:
            f.write(login)
        print('case-four run')