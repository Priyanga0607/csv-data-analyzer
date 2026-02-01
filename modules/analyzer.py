def basic_analysis(df):
    return {
        "Total Sales": df['Sales'].sum(),
        "Average Sales": df['Sales'].mean(),
        "Max Sale": df['Sales'].max(),
        "Min Sale": df['Sales'].min()
    }

def category_analysis(df):
    return df.groupby('Category')['Sales'].sum()

def top_products(df, n=3):
    return df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(n)
