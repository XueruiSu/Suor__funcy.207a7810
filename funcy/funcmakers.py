from collections.abc import Mapping, Set
from operator import itemgetter

from .strings import re_tester, re_finder, _re_type


__all__ = ('make_func', 'make_pred')


def make_func(f, test=False):
    """TODO: Implement this function"""
    if callable(f):
        return f
    elif isinstance(f, _re_type):
        return re_tester(f) if test else re_finder(f)
    elif isinstance(f, Set):
        return lambda x: x in f
    elif isinstance(f, Mapping):
        return lambda x: f[x]
    else:
        # Assume f is a key to be used with itemgetter
        return itemgetter(f)

def make_pred(pred):
    return make_func(pred, test=True)
