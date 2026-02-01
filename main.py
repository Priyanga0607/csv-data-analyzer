from modules.loader import load_csv
from modules.cleaner import clean_data
from modules.analyzer import basic_analysis, category_analysis, top_products
from modules.visualizer import plot_category_sales

def save_report(summary, category_sales, top_products):
    with open("output/summary_report.txt", "w") as f:
        f.write("CSV DATA ANALYSIS REPORT\n")
        f.write("------------------------\n\n")
        for key, value in summary.items():
            f.write(f"{key}: {value}\n")

        f.write("\nCategory-wise Sales:\n")
        f.write(str(category_sales))

        f.write("\n\nTop Products:\n")
        f.write(str(top_products))

def main():
    df = load_csv("data/sales_data.csv")
    if df is None:
        return

    df = clean_data(df)
    df.to_csv("output/cleaned_data.csv", index=False)

    while True:
        print("\n===== CSV DATA ANALYZER =====")
        print("1. View Basic Analysis")
        print("2. View Category-wise Sales")
        print("3. View Top Products")
        print("4. Visualize Category Sales")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            summary = basic_analysis(df)
            for k, v in summary.items():
                print(f"{k}: {v}")

        elif choice == "2":
            print(category_analysis(df))

        elif choice == "3":
            print(top_products(df))

        elif choice == "4":
            plot_category_sales(category_analysis(df))

        elif choice == "5":
            save_report(
                basic_analysis(df),
                category_analysis(df),
                top_products(df)
            )
            print("📁 Report saved in output folder")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
