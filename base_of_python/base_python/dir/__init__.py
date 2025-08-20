from . import base2 #.は同じ階層を示す

from .base1 import print_msg as base1_msg
from .base2 import print_msg as base2_msg


__all__ = ["base2_msg"]#all1に入ったものだけ読み込まれる