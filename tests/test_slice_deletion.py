import pytest

from sortedcontainers import SortedDict, SortedSet


class ChangingIndex:
    def __init__(self, value):
        self.value = value

    def __index__(self):
        value = self.value
        self.value += 1
        return value


@pytest.mark.parametrize('view', [None, 'keys', 'items', 'values'])
@pytest.mark.parametrize(
    'bounds', [(None, 1, None), (4, None, -2), (-10, None, -1), (1, 5, 2)]
)
def test_delete_slice_evaluates_bounds_once(view, bounds):
    expected = list(range(6))
    if view is None:
        container = target = SortedSet(expected)
    else:
        container = SortedDict.fromkeys(expected)
        target = getattr(container, view)()

    index = slice(*(ChangingIndex(v) if v is not None else None for v in bounds))
    del target[index]
    del expected[slice(*bounds)]

    assert list(container) == expected
    assert len(container) == len(expected)
    container._check()
