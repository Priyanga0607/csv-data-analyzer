def clean_data(df):
    df = df.drop_duplicates()
    df['Sales'] = df['Sales'].fillna(0)
    return df
