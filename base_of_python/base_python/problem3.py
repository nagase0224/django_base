
pattern = {0:"グー", 1:"チョキ", 2:"パー"}
number = 0
win = 0
lose = 0

def janken():#じゃんけんの動作すべてが入っているが、勝敗判定でTrue,Falseにするとグローバル変数を使わずに綺麗にできる?
    global win, lose, number
    your_hand = input("じゃんけん何を出す？")
    if all((your_hand != "グー", your_hand != "チョキ", your_hand != "パー")):#if my_hand not in ("グー","チョキ","パー")
        your_hand = input("再入力してください")
    enem_hand = pattern.get(number%3)
    print(f"あなたの出した手：{your_hand}、相手の出した手{enem_hand}")
    if your_hand == enem_hand:
        print("あいこ")
    elif any((your_hand == "グー" and enem_hand == "チョキ", your_hand == "チョキ" and enem_hand == "パー", your_hand == "パー" and enem_hand == "グー")):
        print("あなたは勝ちました")
        win = 1
    else:
        print("あなたの負け、再チャレンジ")
        lose += 1
    number += 1

while True:#ここでグローバル変数を変更するべきだった
    janken()
    if win == 1:
        break
    elif lose == 3:
        print("あなたは負けました")
        break