#71

class Car:
    """車クラス"""
    country = "Japan"
    year = 2019
    name = "Prius"
    def print_name(self):
        print("print_name実行")
        print(self.name)

my_car = Car()
print(my_car.year)
my_car.print_name()
list_a = [Car, Car()]
second_car = list_a[0]()
second_car.print_name()
list_a[1].print_name()
#help(Car) #詳細解説

#72
class SampleA():
    class_val = "class val"  #クラス変数

    def set_val(self):
        self.instance_val = "instance val"  #インスタンス変数
    
    def print_val(self):
        print("クラス変数 = {}".format(self.class_val))
        print("インスタンス変数 = {}".format(self.instance_val))

instance_a = SampleA()#インスタンス化
instance_a.set_val()
print(instance_a.instance_val)
instance_a.print_val()
print(SampleA.class_val)#クラス変数
#print(instance_a.__class__.class_val)#同様
instance_b = SampleA()
instance_b.__class__.class_val = "class val 2"#クラス変数はインスタンス問で共有
instance_a.print_val()

#73
#__init__はコンストラクタ呼ばれ、インスタンス作成時に自動で起動
class SampleClass:
    def __init__(self,msg,name=None):
        print("コンストラクタが呼ばれました")
        self.msg = msg
        self.name = name
    
    def print(self):
        print(self.msg,self.name)
    
    def __del__(self): #インスタンス削除時に起動するデストラクタ
        print("delが呼び出されました")

instance = SampleClass("Hello","jiro")
instance.print()
del instance

#74
class SC:
    age = 20
    def __init__(self,name):#コンストラクタ,selfはインスタンスを示す
        self.name = name #インスタンス変数を定義
    
    def instance_method(self):#インスタンスメソッドはインスタンス作成後のみ
        print(self.name)
    
    @classmethod
    def class_method(cls):#クラスメソッドはいつでも使える(インスタンスからでも)、clsはクラスを示す
        print(cls.__name__)

    @staticmethod
    def static_method():#スタティックメソッドはいつでも使える
        print("Hello World")

SC.class_method()

#75
#__str__はprint(インスタンス名)などで返すべき文字列をreturnで指定
#__bool__はifなどで呼ばれたとき返すべきbool値、条件を指定
#__len__はlen()で呼ばれたとき返すべき値（変数）をlen(sc.name)で返す
#__eq__は==で呼ばれたときの条件を指定
#__hash__はset、辞書のカギとして呼ばれたとき判定する値を返す

#78
#class Person:の後にclass Employee(Person):で継承すると、プロパティとメソッドをEmployeeも使える
#また、super().親クラスのメソッド(#__init__など)(name,age)により、nameとageを初期化できる
#同名のメソッドを宣言してオーバーライド(上書き)することも、引数や戻り値を変えてオーバーロード(複数定義)することもできる。

#80
#class Class_C(Class_A,Class_B)と書くことで多重に継承できる。
#super().ではなく、Class_A.などでちゃんと指定してメソッドを呼ぶ

#81
class MetaException(Exception):
    pass

class Meta1(type):#メタクラスでクラスの設計図を描く
    def __new__(metacls, name, bases, class_dict):#class自身、クラス名、継承元、クラスの中身
        print(f"metacls = {metacls}")
        print(f"name = {name}")
        print(f"bases = {bases}")
        print(f"clss_dict = {class_dict}")

        if "my_var" not in class_dict.keys():#クラスの内容を確認可能
            raise MetaException("my_varを定義してね")

        return super().__new__(metacls, name, bases, class_dict)
    
class ClassA(metaclass = Meta1):
    a = "123"
    my_var = "AAA"
    pass

#82
from abc import abstractmethod, ABCMeta

class Human(metaclass = ABCMeta): #親クラスがAbstract Base Classであることを示す

    def __init__(self,name):
        self.name = name

    @abstractmethod #サブクラスが使えるメソッド
    def say_something(self):
        pass

    def say_name(self):
        print(self.name)

#ポリモフィズム
class Woman(Human):
    def say_something(self): #abstractmethodを親クラスが持つなら同名のメソッドを持つ必要がある。
        print("女性: 名前は = {}".format(self.name))

class Man(Human):
    def say_something(self): #abstractmethodを親クラスが持つなら同名のメソッドを持つ必要がある。
        print("男性: 名前は = {}".format(self.name))


num = input("0か1を入力してください")
if num == "0":
    human = Man("Taro")
elif num == "1":
    human = Woman("Hanako")
else:
    print("入力が間違っています")
human.say_something()

#83
#__を変数の前に着けてPrivate変数化する(self.__name = name)
#クラスの外でprint(human.__name)としてもprivateなので表示されないが、pirnt(human._Classname__name)とするとアクセスできる

#84
#private変数を外から扱うとき、getterとsetterを用いる
class Human:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    def set_name(self,name):
        self.__name = name

    name = property(get_name, set_name)

    def print_msg(self):
        print(self.__name)

he = Human("Taro")
print(he.name)
he.name = "Jiro"
he.print_msg()

#85
# @変数名.setter と @property を同名の関数(name、ageなど)の上に置くと
# instance.name = "Taro" で@name.setter が起動し、(setter)
# print(instance.name) で @property が起動する(getter)

#87
file_path = "resources/input.csv"
f = open(file_path, mode = "r", encoding = "utf-8") #ファイルを開く
# line = f.read() #中身をすべて読み込む
# print(line) 
# lines = f.readlines() #中身を配列で読み込むが、全部読み込んで読み込み位置が最後尾になるのでこれ以上読み込めない
# print(lines)

while (line := f.readline()):
    print(line.rstrip("\n"))

f.close()

with open(file_path, mode="r", encoding = "utf-8") as f:
    lines = f.readlines()
    print(lines)


#88
# mode = "r" は上書きモード
# mode = "a" は追記
# write() は文字列の書き込み
# writelines() はリストを繋げて書き込み
file_path = "resources/output.csv"

f = open(file_path, mode= "w", encoding= "utf-8",newline="\n")
f.write("あああ\nいいい")
f.close

with open(file_path,mode="a", encoding="utf-8", newline="\n") as f:
    list_a = [
        ["A", "B", "C"],
        ["あ","い","う"]
    ]
    for x in list_a:
        f.write("\n")
        f.writelines(",".join(x))

#89
class WithTest:

    def __init__(self,file_name):
        print("init called")
        self.__file_name =file_name

    def __enter__(self):
        print("enter called")
    
    def __exit__(self, exc_type, exc_val, traceback):
        print("exit called")

with WithTest("resources/output.txt") as t: #まず__init__と__enter__が呼ばれ、処理終了後に__exit__が呼ばれる
    print("with の中")
    t.write("ああああ")