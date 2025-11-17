import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("パングラム")
root.geometry("1000x900")
root.configure(bg="white")

saved_pangrams = []      # 保存されたパングラム
temp_tanka = None        # 一時保存中の短歌（未完成）を保持


# =============================
# タイトル画面
# =============================
def show_title_screen():
    for widget in root.winfo_children():
        widget.destroy()

    top_frame = tk.Frame(root, bg="white")
    top_frame.pack(side="top", fill="x")

    title_label = tk.Label(top_frame, text="パングラム", font=("MS Mincho", 48), bg="white")
    title_label.pack(pady=30)

    mid_frame = tk.Frame(root, bg="white")
    mid_frame.pack(fill="both", expand=True, padx=20)

    if saved_pangrams:
        tk.Label(mid_frame, text="これまでのパングラム", font=("MS Mincho", 24), bg="white").pack(pady=10)

        scroll_frame = tk.Frame(mid_frame, bg="white")
        scroll_frame.pack(fill="x", pady=(10, 10))

        canvas = tk.Canvas(scroll_frame, bg="white", height=350)
        canvas.pack(side="left", fill="x", expand=True)

        x_scroll = tk.Scrollbar(scroll_frame, orient="horizontal", command=canvas.xview)
        x_scroll.pack(side="bottom", fill="x")
        canvas.configure(xscrollcommand=x_scroll.set)

        display_area = tk.Frame(canvas, bg="white")
        canvas.create_window((0, 0), window=display_area, anchor="nw")

        breaks = [7, 12, 18, 23, 30, 35, 42, 47]
        for idx, pangram in enumerate(saved_pangrams):
            pangram_frame = tk.Frame(display_area, bg="white", bd=2, relief="ridge")
            pangram_frame.grid(row=0, column=idx, padx=60, pady=30)

            for col, b in enumerate(reversed(breaks)):
                col_frame = tk.Frame(pangram_frame, bg="white")
                col_frame.grid(row=0, column=col, padx=6)
                rev_index = len(breaks) - col - 1
                end = breaks[rev_index]
                start = 0 if rev_index == 0 else breaks[rev_index - 1]
                segment = pangram[start:end]

                for ch in segment:
                    lbl = tk.Label(col_frame, text=ch, font=("MS Mincho", 20), bg="white")
                    lbl.pack()

        display_area.update_idletasks()
        canvas.config(scrollregion=canvas.bbox("all"))

    else:
        tk.Label(mid_frame, text="（まだパングラムはありません）", font=("MS Mincho", 16), bg="white").pack(pady=20)

    bottom_frame = tk.Frame(root, bg="white")
    bottom_frame.pack(side="bottom", fill="x", pady=20)

    button_container = tk.Frame(bottom_frame, bg="white")
    button_container.pack(pady=10)

    start_button = tk.Button(button_container, text="新しく作る", font=("MS Mincho", 18),
                             command=show_tanka_screen, bg="#d0f0ff", relief="raised", width=14)
    start_button.grid(row=0, column=0, padx=20)

    howto_button = tk.Button(button_container, text="遊び方", font=("MS Mincho", 18),
                             command=show_howto_screen, bg="#f8f8d0", relief="raised", width=14)
    howto_button.grid(row=0, column=1, padx=20)

    about_button = tk.Button(button_container, text="パングラムとは", font=("MS Mincho", 18),
                             command=show_about_screen, bg="#d0f8e0", relief="raised", width=14)
    about_button.grid(row=0, column=2, padx=20)


# =============================
# 遊び方画面
# =============================
def show_howto_screen():
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="遊び方", font=("MS Mincho", 36), bg="white").pack(pady=30)
    text = (
        "① 下の五十音から文字をクリックして選びます。\n"
        "　右クリックで\n"
        "　濁音(例:「が」、「だ」など)\n"
        "　半濁音(例:「ぱ」、「ぴ」など)\n"
        "　拗音、促音(例:「ゃ」、「っ」など)\n"
        "　なども選択可能。\n"
        "② 上に短歌が自動で組み上がります。\n"
        "③ すべての仮名を使うと「完成」ボタンが押せます。\n\n"
        "※ パングラムとは、全ての仮名を使って短歌を作る遊びです。"
    )
    tk.Label(root, text=text, font=("MS Mincho", 20), bg="white", justify="left").pack(padx=50, pady=30)

    tk.Button(root, text="戻る", font=("MS Mincho", 18),
              command=show_title_screen, bg="#d0f0ff", relief="raised", width=10).pack(pady=40)


# =============================
# パングラムとは画面
# =============================
def show_about_screen():
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="パングラムとは", font=("MS Mincho", 36), bg="white").pack(pady=30)
    text = (
        "パングラムとは、文字体系の全ての文字を使って作る文のことです。\n"
        "英語では “The quick brown fox jumps over the lazy dog.” が有名。\n\n"
        "日本語では五十音すべてを使って作る短歌や詩を指し、\n"
        "このアプリではすべての仮名を使う短歌作りを楽しめます。"
    )
    tk.Label(root, text=text, font=("MS Mincho", 20), bg="white", justify="left").pack(padx=60, pady=30)

    tk.Button(root, text="戻る", font=("MS Mincho", 18),
              command=show_title_screen, bg="#d0f0ff", relief="raised", width=10).pack(pady=40)


# =============================
# 短歌入力画面
# =============================
def show_tanka_screen():
    global temp_tanka
    for widget in root.winfo_children():
        widget.destroy()

    tanka_structure = [7,5,6,5,7,5,7,5]
    texts = []

    display_frame = tk.Frame(root, bg="white")
    display_frame.pack(side="top", fill="both", expand=True, padx=20, pady=(20,10))

    def get_current_text():
        return "".join(t.get("1.0", "end-1c").replace("\n","") for t in texts)

    def restore_temp_text():
        if not temp_tanka:
            return
        content = temp_tanka
        for t, max_chars in zip(texts, tanka_structure):
            t.config(state="normal")
            portion, content = content[:max_chars], content[max_chars:]
            for ch in portion:
                t.insert("end", ch + "\n")
            t.config(state="disabled")

    def on_delete(event, t):
        t.config(state="normal")
        content = t.get("1.0", "end-1c").replace("\n", "")
        if len(content) > 0:
            t.delete(f"1.0 + {len(content)-1} chars", tk.END)
        t.config(state="disabled")
        return "break"

    def insert_kana(kana):
        for t, max_chars in zip(texts, tanka_structure):
            t.config(state="normal")
            content = t.get("1.0", "end-1c").replace("\n","")
            if len(content) < max_chars:
                t.insert("end", kana)
                if len(content) + 1 < max_chars:
                    t.insert("end", "\n")
                t.config(state="disabled")
                check_completion()
                return
            t.config(state="disabled")

    for i, max_chars in enumerate(tanka_structure):
        t = tk.Text(display_frame, wrap="char", font=("MS Mincho",28),
                    width=2, height=max_chars, undo=False, bg="white",
                    relief="flat", highlightthickness=1, highlightbackground="#ccc")
        t.pack(side="right", padx=10, fill="y")
        t.config(state="disabled")
        t.bind("<Key>", lambda e: "break")
        t.bind("<BackSpace>", lambda e, tx=t: on_delete(e, tx))
        texts.append(t)

    gojuon_rows = [
        ["あ","い","う","え","お"],
        ["か","き","く","け","こ"],
        ["さ","し","す","せ","そ"],
        ["た","ち","つ","て","と"],
        ["な","に","ぬ","ね","の"],
        ["は","ひ","ふ","へ","ほ"],
        ["ま","み","む","め","も"],
        ["や","","ゆ","","よ"],
        ["ら","り","る","れ","ろ"],
        ["わ","","","","を"],
        ["ん","","","",""]
    ]

    kana_variants = {
        "か":["か","が"], "き":["き","ぎ"], "く":["く","ぐ"], "け":["け","げ"], "こ":["こ","ご"],
        "さ":["さ","ざ"], "し":["し","じ"], "す":["す","ず"], "せ":["せ","ぜ"], "そ":["そ","ぞ"],
        "た":["た","だ"], "ち":["ち","ぢ"], "つ":["つ","づ","っ"], "て":["て","で"], "と":["と","ど"],
        "は":["は","ば","ぱ"], "ひ":["ひ","び","ぴ"], "ふ":["ふ","ぶ","ぷ"], "へ":["へ","べ","ぺ"], "ほ":["ほ","ぼ","ぽ"],
        "や":["や","ゃ"], "ゆ":["ゆ","ゅ"], "よ":["よ","ょ"]
    }

    kana_frame = tk.Frame(root, bg="white")
    kana_frame.pack(side="bottom", fill="x", padx=20, pady=10)

    click_counts = {}

    def on_click(kana, count_label):
        click_counts[kana] = click_counts.get(kana, 0) + 1
        count_label.config(text=str(click_counts[kana]))
        insert_kana(kana)

    def on_right_click(event, kana, count_label):
        if kana in kana_variants:
            menu = tk.Menu(root, tearoff=0)
            for v in kana_variants[kana]:
                menu.add_command(label=v, command=lambda k=v: on_click(k, count_label))
            menu.tk_popup(event.x_root, event.y_root)

    for i, row in enumerate(gojuon_rows):
        for j, kana in enumerate(row):
            if kana == "":
                continue
            cell = tk.Frame(kana_frame, bg="white")
            cell.grid(row=j, column=len(gojuon_rows)-i, padx=4, pady=4)

            count_label = tk.Label(cell, text="0", font=("Arial",8), bg="white")
            count_label.place(relx=0.8, rely=0.1)

            chk = tk.Checkbutton(cell, text=kana, variable=tk.StringVar(value="off"),
                                 onvalue=kana, offvalue="off",
                                 command=lambda k=kana, lbl=count_label: on_click(k, lbl),
                                 font=("MS Mincho",14), width=3, height=1,
                                 indicatoron=False, relief="raised",
                                 bg="white", selectcolor="#d0f0ff", activebackground="#b0e0ff")
            chk.pack()
            chk.bind("<Button-3>", lambda e, k=kana, lbl=count_label: on_right_click(e, k, lbl))

    def check_completion():
        total_kana = [k for row in gojuon_rows for k in row if k]
        used = set()
        for k in total_kana:
            for v in kana_variants.get(k, [k]):
                if click_counts.get(v, 0) > 0:
                    used.add(k)
                    break
        if len(used) == len(total_kana):
            complete_button.config(state="normal", bg="#a0ffa0")

    def show_complete_screen():
        global temp_tanka
        pangram = get_current_text()
        saved_pangrams.append(pangram)
        temp_tanka = None
        show_title_screen()

    # ✅ 修正版: 「いいえ」を選んだら temp_tanka を削除
    def go_back_to_title():
        global temp_tanka
        current_text = get_current_text()
        if current_text.strip():
            result = messagebox.askyesnocancel("確認", "現在の短歌を保存して戻りますか？")
            if result is None:
                return  # キャンセル
            elif result:
                temp_tanka = current_text  # 一時保存
            else:
                temp_tanka = None  # 保存せず破棄
        show_title_screen()

    complete_button = tk.Button(root, text="完成", font=("MS Mincho", 20),
                                command=show_complete_screen, state="disabled",
                                bg="#f0f0f0", relief="raised", width=10)
    complete_button.pack(pady=10)

    back_button = tk.Button(root, text="戻る", font=("MS Mincho", 18),
                            command=go_back_to_title, bg="#ffd0d0", relief="raised", width=10)
    back_button.pack(pady=10)

    restore_temp_text()


# =============================
# 起動時タイトル表示
# =============================
show_title_screen()
root.mainloop()
