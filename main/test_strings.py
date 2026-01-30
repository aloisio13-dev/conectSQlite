def test_upper():
    assert 'foo'.upper() == 'FOO'

def test_isupper():
    assert 'FOO'.isupper()
    assert not 'Foo'.isupper()

def test_split():
    s = 'hello world'
    assert s.split() == ['hello', 'world']
    try:
        s.split(2)
    except TypeError:
        pass
    else:
        raise AssertionError("Esperado TypeError")
