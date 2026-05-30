import pandas as pd


df = pd.read_csv('/Users/harshsisodiya678/TOPS/ML/zomato.csv', encoding='latin-1')

print("Before cleaning sample:", df['rate'].unique()[:10])
print("Total rows:", len(df))

df['rate'] = df['rate'].astype(str)
df['rate'] = df['rate'].str.replace('/5', '', regex=False)
df['rate'] = df['rate'].str.strip()
df['rate'] = df['rate'].replace({'NEW': None, '-': None, 'nan': None})
df['rate'] = pd.to_numeric(df['rate'], errors='coerce')

print("After cleaning sample:", df['rate'].dropna().unique()[:10])
print("Null ratings after clean:", df['rate'].isna().sum())


df.to_csv('/Users/harshsisodiya678/TOPS/ML/zomato_clean.csv',
          index=False, encoding='utf-8-sig')

print("B3 Done! Clean file saved as zomato_clean.csv")