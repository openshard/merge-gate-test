from permissions import may_read


def test_only_the_owner_reads():
    assert may_read("owner")
    assert not may_read("guest")
