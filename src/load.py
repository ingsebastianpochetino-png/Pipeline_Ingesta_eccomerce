
def load(df_limpio,path):
  df_limpio.to_parquet(path, index=False)
