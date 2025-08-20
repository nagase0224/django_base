
#26
print('hello world')
greeting = "hello world"
print(greeting)
print(f"{greeting}!")
print("{}!".format(greeting))


#27
value = 10
print(value // 6)
value *= 3
print(value)

#28
height=1.72
print(type(height))
value=8
print(value >> 2)#2
print(value << 4)#128
print(17 & 24)#10001 & 11000
print(7 | 11)#111 | 1011
print(7 ^ 11)#111 ^ 1011



#29
age=0b10111#2進数
print(age)#出力は23
age=0o14#8進数
print(age)#出力は12
age=0x1f#16進数
print(age)#出力は31
print(bin(11))
print(oct(81))
print(hex(10))

#30
a=1+3j
b=3+5j
print(a,b)
print(a+b)
print(a-b)
print(a*b)
a=complex(1,3)#複素数の生成
b=complex(3,5)
print(a,b)
print(a + b)
print(a - b)
print(a * b)
print(a.real)#実部
print(a.imag)#虚部


#31
fruits = """apple
banana
grape"""
print(fruits)
byte_fruit = fruits.encode("utf-8")#文字列をバイト型に変換
print(byte_fruit)
print(type(byte_fruit))
str_fruit = byte_fruit.decode("utf-8")#バイト型を文字列に変換
print(str_fruit)
print(type(str_fruit))

#32
msg = " ABC "
print(msg)
print(msg.strip())#空白を消す
msg = "ABCDEFABC"
print(msg.strip("CBA"))#要素を消す
print(msg.lstrip("CBA"))#要素以外が出てくるまで左側から消す
print(msg.rstrip("CBA"))#要素以外が出てくるまで右側から消す
print(msg.upper())#大文字に変換
print(msg.lower())#小文字に変換
msg = "ABCdefABCabc"
print(msg.swapcase())#大文字と小文字を入れ替え
print(msg.replace("ABC","abc",1))#1回だけ置き換え
print(msg.replace("ABC","abc"))#全て置き換え
print(msg.capitalize())#最初の文字を大文字に変換

#33
msg = "hello, my name is taro"
print(msg[1:5])#1から5の手前までの４文字
print(msg[1:10:2])#1から10の手前までの文字を2つ飛ばしで
print("hello {}".format("Taro"))
name = "Taro"
print(f"hello{name}")
print(name.islower())#小文字かどうかTrueとFalseで返す
print(name.isupper())#大文字かどうかTrueとFalseで返す
msg = "ABCDEFABC"
print(msg.find("ABC"))#ABCの位置を返す
print(msg.rfind("ABC"))
print(msg.index("ABC"))#ABCの位置を返す
print(msg.rindex("ABC"))
print(msg.find("ABCF"))#-1が返される
#print(msg.index("ABCF")) エラーが起こる

#36
numbers = [1, 2, 3, 4, 5]
numbers.reverse()#リストの順番を逆にする
print(numbers)
print(numbers[1:5:2])
numbers = [1, 2, 3, 4, 5]
numbers.extend([6, 7, 8])#リストの末尾に追加
print(numbers)
numbers.insert(0, 0)#0を先頭に追加
print(numbers)
numbers = [1,1,1,2,2,3,4,5]
numbers.remove(1)#左から探して1を削除
print(numbers)
print(numbers.pop())#末尾の要素を削除して返す（非破壊的なので戻り値を持つ）
print(numbers.index(2))#2の位置を左から探して返す
numbers_a = numbers.copy()#リストのコピー（copyなしだとnumbersの参照元もnumbers_aに）
print(numbers_a)
numbers.sort()#リストをソート（昇順）破壊的
print(numbers)
numbers_a = sorted(numbers_a)#リストをソート（昇順）非破壊的
print(numbers_a)


#38
car = {"brand": "Toyota", "model": "Corolla", "year": 2020}
print(car["brand"])
print(car.get("model"))  # 値がなくてもNoneが返る(エラーにならない)
print(car.get("color", "Not Found"))  # キーがない場合のデフォルト値を指定
print(car.keys())  # キーのリストを取得
print(car.values())  # 値のリストを取得
print(car.items())  # キーと値のペアを取得
for k, v in car.items():
    print(f"key = {k}, value = {v}")  # キーと値をループで表示
if "brand" in car:
    print("car brand is {}".format(car["brand"]))  # キーが存在するかチェック


#39
car = {"brand": "Toyota", "model": "Corolla", "year": 2020}
tmp_car = {"country": "japan", "prefecture": "Aichi", "model": "Prius"}
car.update(tmp_car)  # 辞書の更新
value = car.pop("model")
print(car)
print(value)
car.clear()
print(car)
del car #辞書を削除

#40
fruit = ("apple", "banana", "orange")#タプルは値を変更できない(アクセススピードがリストより早い、辞書のキーとしてハッシュ化して利用、絶対変わらないものに使う)
fruit = fruit + ("grape",)#,がないとstr扱い
print(fruit)
print(list(fruit))
print(tuple(fruit))

#41
set_a = {"a", "b", "c", "a"}#ハッシュ化できないためリストは入らない
print(set_a)
if "a" in set_a:
    print("aはset_aの中にあるよ")
set_a.add("A")
print(set_a)
set_a.remove("A")#存在してない要素を消すとエラーに
print(set_a)
set_a.discard("a")#存在してない要素を消してもエラーにならない
print(set_a)
value = set_a.pop()#ランダムに一つ取り出す
print(value, set_a)
set_a.clear()
print(set_a)#中身を消す

#42
s = {"a", "b", "c"}
t = {"b", "c", "d"}
u = s | t #和集合
u = s & t #積集合
#s.inersection(t)
u = s - t #差集合
#s.difference(t)
u = s ^ t #対象差集合
#s.symmetric_difference(t)
s |= t
print(s)
s = {"apple", "banana"}
t = {"apple", "banana", "lemon"}
u = {"cherry"}
print(s.issubset(t))#sはtの部分集合か
print(t.issuperset(s))#tはsの上位集合か
print(t.isdisjoint(s))#sとtは互いに素か
print(t.isdisjoint(u))#uとtは互いに素か

#43
val = 40
is_under_50 = val <50
print(dir(val))

