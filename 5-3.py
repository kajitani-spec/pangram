import tkinter as tk
root=tk.Tk()
root.title("tkinter3")
root.geometry("300x200")
main_label=tk.Label(root,text="あなたは学生ですか?")
var=tk.BooleanVar()
check=tk.Checkbutton(root,text="はい、学生です",variable=var)
check.pack()
main_label.pack()
root.mainloop()
print(var.get())

radio_frame=tk.Frame(root)
radio_frame.pack()
gender_var=tk.StringVar()
man=tk.Radiobutton(root,text="男",variable=gender_var,value="男")
man.pack(side="left")
woman=tk.Radiobutton(root,text="女",variable=gender_var,value="女")
woman.pack(side="right")
def exit():
    root.destroy()
exit_button=tk.Button(root,text="完了",command=exit)
exit_button.pack(side="button")

menu=tk.Menu(root)
root.config(menu=menu)

file_menu=tk.Menu(menu,tearoff=0)
file_menu.add_command(label="完了",command=exit)

root.mainloop()
if var.get()==True:
    print("お前は学生と"+gender_var.get())
else:
    print("お前は学生じゃない"+gender_var.get())