#44
#none,false,0,"",空のリスト、辞書、タプル、セットは偽(false)

#45
if all((True, True, True)):#イテラブルが因数（この場合はタプル）
    print("allは全てがTrueの時にTrueを返す")

if any((False, False, True)):
    print("anyはTrueが一つあればTrueを返す")

#47
human = {"Name": "Taro", "Age": 20, "Gender": "Man"}
for k in human:#for i in dictだと、iはキーを返す
    print(k, human[k])

#48
sample = ["A", "B", "C"]
for i, v in enumerate(sample):#iにインデックス、vに値
    print(i, v)
#for a, b in zip(list_a,list_b):#複数のリストを同時にループする

#49
for i in range(3):
    continue#breakはelseを実行せず、continueは実行する
else:
    print("ループ終了")#elseはfor文が終わってから実行

#50
i = 0
while (i:=i+1) < 10:#セイウチ演算子で代入と比較
    print(i)

#52
try:#例外処理
    a=10/0
except ZeroDivisionError as e:#exceptによってエラー以降も処理継続
    print(e,type(e))
    import traceback
    #traceback.print_exc()#エラーの詳細を出力可能
except IndexError:#エラーは複数併記可能
    print("InedxError発生")
#例外はExceptionと書けば全部行ける#他にはindexError, KeyError, ValueError
else:
    print("else")#エラーが起きなかったら実行(強制的にエラーを起こす利用法)
finally:
    print("finally")#エラーにかかわらず最後に実行

#53
class MyException(Exception):#例外自作
    pass

def divide(a, b):
    if b == 0:
        raise MyException("0で割り切れいないよ")#エラーを発生させる
    else:
        c = a / b
        return c

try:
    c = divide(10,0)
except Exception as e:
    print(e,type(e))

