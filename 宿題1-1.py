import tkinter as tk

from tkinter import messagebox
root=tk.Tk()
root.title("私のアプリ")
root.geometry("400x400")
text=tk.Label(root,text="こんにちは!")
text.pack()
text2=tk.Label(root,text="名前を入力してください")
text2.pack()
text2=tk.Label(root,text="一つ目の数字を入力してください")
text2.pack()
num1=tk.Entry(root)
num1.pack()
text3=tk.Label(root,text="二つ目の数字を入力してください")
text3.pack()
num2=tk.Entry(root)
num2.pack()
text4=tk.Label(root,text="計算式の記号を入力してください")
text4.pack()
symbol=tk.Entry(root)
symbol.pack()
def on_send():
    input_num1=num1.get()
    input_num2=num2.get()
    input_symbol=symbol.get()
    if input_symbol=="+":
        tk.messagebox("計算",f"{input_num1}+{input_num2}={input_num1+input_num2}")
    elif input_symbol=="-":
        tk.messagebox("計算",f"{input_num1}-{input_num2}={input_num1-input_num2}")
    elif input_symbol=="*":
        tk.messagebox("計算",f"{input_num1}*{input_num2}={input_num1*input_num2}")
    elif input_symbol=="/":
        tk.messagebox("計算",f"{input_num1}/{input_num2}={input_num1/input_num2}")
button=tk.Button(root,text="送信",command=on_send)
button.pack()
root.mainloop()