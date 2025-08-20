import sys  

print(sys.path) #pathをかくにん　
sys.path.append("D:\\")
print(sys.path)

import sub #読み込む # import sub == from . import sub

sub.sample_a()
class_a = sub.ClassA()
class_a.print_a()
print(sub.VAR)

from sub import sample_a as sa, ClassA as ca #読み込む　#from import *　ですべてimport

sa()

ins =ca()
ins.print_a()

import dir.base2 as base #base1と関数名が被るならas base1_print と名前を変える

base.print_msg()

# from dir import  #from dirで__init__が起動する
# base2.print_msg()

from dir import base1_msg
base1_msg()

from dir import *
base2_msg