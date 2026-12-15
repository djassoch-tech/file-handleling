import pandas as pd

scores = [98500, 87300, 76840, 782643]
player = pd.Series(scores, index=["nightwold", "starblaxz","pixelking", "ironstorm"])

print(player)


data= {"player": ["nightwold", "starblaze", "pixelking","ironstorm"],
       "level": [42,38,26,30,25],
       "score": [ 23467, 87529, 75625,98324,53950],
       "wins": [210, 186,85,74,400]
       }
df = pd.DataFrame(data)
print(df)

print("Row 0 (topplayer):")
print(df.loc[0])
print()
print("rows 2 and 3:")
print(df.loc[2:3])

full_df = pd.read_csv("leaderboard.cvs")
print(full_df.head())
print()
print("last 3 rows(tail):")
print(full_df.taild[3])
print()
print("dataset info:")
print(full_df.info)

clean_df = full_df.dropna()
print(clean_df.to_string())