import matplotlib.pyplot as plt

def plot_category_sales(category_sales):
    category_sales.plot(kind='bar')
    plt.title("Category-wise Sales")
    plt.xlabel("Category")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.show()
