#54
#def numax(a:int,b:int):#型にヒントを出せる]

#55
def sample1(arg1,arg2=100):#デフォルト引数
    print(arg1, arg2)
sample1(50)

def sample2(*arg1, **arg2,):#可変長タプル、可変長辞書
    print(arg1)
    print(arg2)

sample2(10, 20, 30, a = 100, b = 200)

#56
#関数内でglobal animal = catとすると、グローバル変数のanimalを変更できる
id(sample2)#データのアドレス（関数内か関数外かの判断可能）を取得

#58
def outer():
    a = 100
    def inner():#inner関数はouter関数外では使えない
        print("A")
        nonlocal a  #nonlocalによりアドレスが同じになり、inner関数内の変更がouter関数内に作用
        print(id(a))
    inner()
    print(id(a))

outer()


#59
def generator(max):#ジェネレータ関数はメモリの無駄遣い対策(逐次生成できる)
    print("ジェネレータ作成")
    for n in range(max):
        yield n
        print("yield実行")

gen = generator(10)
n = next(gen)#nextでジェネレータ関数が呼び出され、yieldで値が返される。
print("n = {}".format(n))
n = next(gen)
print("n = {}".format(n))

#60
def generator(max):
    print("ジェネレータ作成")
    for n in range(max):
        try:
            x = yield n
            print("x = {}".format(x))
            print("yield実行")
        except ValueError as e:
            print("throwを実行しました")
gen = generator(10)
next(gen)
gen.send(100)#yieldに戻り値として値を送る
#gen.throw(ValueError("Invalid Value")) #例外を発せさせる
gen.close()#genを終わらせる

#62
#サブジェネレータに処理が移行する(yield fromによる)と、nextやsendはサブジェネレータでの実行を指す
def sub_sub_generator():
    yield "Sub Subのyield"
    return"sub sub のreturn"

def sub_generator():
    yield "subのyield"
    res = yield from sub_sub_generator()
    print("sub res = {}".format(res))
    return "subのreturn"

def generator():
    yield "generatorのyield"
    res = yield from sub_generator()
    print("gen res = {}".format(res))
    return "generatorのreturn"

gen = generator()
print(next(gen))
print(next(gen))
print(next(gen))


#64
def print_hello():
    print("hello")

def print_goodbye():
    print("goodbye")

var = ["AA", "BB", print_hello, print_goodbye]
var[2]()
var[3]()

def print_world(msg):
    print("{} world".format(msg))

def print_konnichiwa():
    print("こんにちは")

def print_hello(func):
    func("hello")
    return print_konnichiwa

var = print_hello(print_world)
var()

#65
y = 10
x = 0 if y > 0 else 1 #1行でif
print(x)

lambda_a = lambda x: x * x #lambda 引数: 戻り値
lambda_b = lambda x, y, z = 5: x * y * z
print(lambda_b(4,5,6))


#66
def fib(n):#再起
        return 1 if n < 3 else fib(n-1) + fib(n-2)
print(fib(10))


#67
list_a = (1, 2, 3, "a", 4, "5")#タプル

list_b = [x for x in list_a]#タプルをリスト化
list_c = [x for x in range(100) if x%7 == 0]#条件を付けられる。func(x) == False で関数も条件可
print(list_c)

#69
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("*"*100)
        func(*args,**kwargs)
        print("*"*100)
    return wrapper

@my_decorator
def func_a(*args,**kwargs):
    print("func_aを実行")
    print(args)

@my_decorator
def func_b(*args,**kwargs):
    print("func_bを実行")
    print(args)

func_a(1,2,3)
func_b(1,2,3)

#70

list_a = [1,2,3,4,5]
map_a = map(lambda x:x*2,list_a)#map関数は関数で処理を行うときに用いる
 #長さが同じなら引数は複数のリストでも可
print(map_a)
for x in map_a:
    print(x)