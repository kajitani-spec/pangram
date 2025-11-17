import pandas as pd
df=pd.read_csv('favorite_game.csv')
print(df.head(4))
good_games=df[df['評価']>5]
print(good_games)
bad_games=df[df['評価']<=5]
print(bad_games)
pc_games=df[df['プラットフォーム']=="PC"]
pc_games=df.groupby('プラットフォーム')['名前'].count()
print(pc_games)