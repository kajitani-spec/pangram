import csv

with open("table.csv","r",encoding="utf-8")as f:
    reader=csv.reader(f)
    header=next(reader)
    print(header)
    for row in reader:
        print(f"名前は{row[0]}です。{row[4]}科です。")


favorite_game=[
    ["名前","ジャンル","プラットフォーム","評価"],
    ["Gran Turismo","レーシング","PS5",10],
    ["Dota2","MOBA","PC",1],
    ["Counter-Strike","FPS","PC",2],
    ["どうぶつの森","タモごち","Switch",8],
    ["ブルーアーカイブ","ガッチャ","モバイル",5]
]
with open("favorite_game.csv","w",encoding="utf-8",newline="")as f:
    writer=csv.writer(f)
    writer.writerows(favorite_game)