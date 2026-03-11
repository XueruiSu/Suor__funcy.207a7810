from collections.abc import Mapping, Set
from operator import itemgetter

from .strings import re_tester, re_finder, _re_type


__all__ = ('make_func', 'make_pred')


def make_func(f, test=False):
    if callable(f):
        return f

def make_pred(pred):
    return make_func(pred, test=True)
