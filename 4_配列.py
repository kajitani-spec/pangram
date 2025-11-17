import tkinter as tk
from tkinter import  scrolledtext
from random import  random
from pyexpat.errors import messages

"""
window=tk.Tk()
window.title("私のアプリ")
window.geometry("700x700")
text=tk.Label(window,text="私のアプリ\nようこそ")k
text.pack()
frame=tk.Frame(window,bg="White",bd=2,relief=tk.GROOVE)
frame.pack()
label=tk.Label(frame,text="ラベル")
label.pack(side=tk.LEFT)
btn=tk.Button(frame,text="押して")
btn.pack(side=tk.RIGHT)
label=tk.Label(window,text="終わり")
label.pack()
"""
def MaruBatsu():
    mb_window=tk.Toplevel()
    mb_window.title("マルバツ")
    mb_window.geometry("200x200")

def Kazuate():
    kz_window=tk.Toplevel()
    kz_window.title("カズアテ")
    kz_window.geometry("200x200")

    kz_label=tk.Label(kz_window,text="数を当ててみてください")
    kz_label.pack()
    kz_entry=tk.Entry(kz_window)
    kz_entry.pack()
    def on_send():
        input_suuji=kz_entry.get()
        random_suuji=random.randint(1,10)
        if input_suuji==random_suuji:
            message=tk.Label(kz_window,text="おめでとう")
            random_suuji=random.randint(1,10)
        elif input_suuji>random_suuji:
            message=tk.Label(kz_window,text="もっと小さい!")
        elif input_suuji<random_suuji:
            message = tk.Label(kz_window, text="もっと大きい!")
        message.pack()
        random_suuji.pack()
    btn=tk.Button(kz_window,text="試す")
    btn.pack()


main_window=tk.Tk()
main_window.title("私のアプリ")
main_window.geometry("300x200")

title_label=tk.Label(main_window,text="ゲームを選んでください")
title_label.pack()

btn_marubatsu=tk.Button(main_window,text="マルバツ",command=MaruBatsu)
btn_marubatsu.pack()

btn_kazuate=tk.Button(main_window,text="カズアテ",command=Kazuate)
btn_kazuate.pack()

main_window.mainloop()