import pytest

a = '跳过'

@pytest.mark.parametrize(
    "x,y",
    [('test1',123456),
     pytest.param('test1',123456,marks=pytest.mark.xfail),
     pytest.param('test2',123456,marks=pytest.mark.xfail),
     pytest.param('test2',123456,marks=pytest.mark.skip("跳过这条用例")),
     pytest.param('test3',123456,marks=pytest.mark.skipif(a=='跳过',reason='有条件的跳过')),
    ]
)
def test_one(x,y):
    assert x == 'test1'
    assert y == 123456
