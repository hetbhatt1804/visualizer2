import pandas as pd
import matplotlib.pyplot as plt


class SalesDataAnalyzer:

    def __init__(self):
        self.data = None

    # ---------- Utility Methods ----------
    def _get_int_choice(self, prompt):
        try:
            return int(input(prompt))
        except ValueError:
            return -1

    def _ensure_data_loaded(self):
        if self.data is None:
            print("Data is not available. Please load the dataset first.")
            return False
        return True

    def _list_columns(self):
        print("Available columns:", ", ".join(map(str, self.data.columns)))

    def _get_column(self, prompt, numeric=False):
        self._list_columns()
        col = input(prompt).strip()

        if col not in self.data.columns:
            print("Invalid column name.")
            return None

        if numeric and not pd.api.types.is_numeric_dtype(self.data[col]):
            print("Selected column is not numeric.")
            return None

        return col

    def _show_plot(self):
        plt.show()
        input("Press Enter to continue...")
        plt.close()

    # ---------- Core Features ----------
    def load_data(self):
        path = input("Enter the path of the dataset: ")
        try:
            self.data = pd.read_csv(path)
            print("Dataset loaded successfully!")
        except Exception as e:
            print("Error loading dataset:", e)

    def explore_data(self):
        if not self._ensure_data_loaded():
            return

        print("\nExplore Data")
        print("1. First 5 rows")
        print("2. Last 5 rows")
        print("3. Column names")
        print("4. Data types")
        print("5. Dataset info")

        choice = self._get_int_choice("Enter choice: ")

        actions = {
            1: lambda: print(self.data.head()),
            2: lambda: print(self.data.tail()),
            3: lambda: print(self.data.columns),
            4: lambda: print(self.data.dtypes),
            5: lambda: self.data.info()
        }

        action = actions.get(choice)
        print() if action else print("Invalid choice")
        if action:
            action()

    def dataframe_operations(self):
        if not self._ensure_data_loaded():
            return

        while True:
            print("\nDataFrame Operations")
            print("1. Add two columns")
            print("2. Filter by value")
            print("3. Delete column")
            print("4. Back")

            choice = self._get_int_choice("Enter choice: ")

            if choice == 1:
                c1 = self._get_column("Enter first column: ", True)
                c2 = self._get_column("Enter second column: ", True)
                if c1 and c2:
                    new_col = input("Enter new column name: ")
                    self.data[new_col] = self.data[c1] + self.data[c2]
                    print(f"{new_col} created successfully.")

            elif choice == 2:
                col = self._get_column("Enter column: ")
                if col:
                    val = input("Enter value to filter: ")
                    result = self.data[self.data[col] == val]
                    print(result if not result.empty else "No matching records.")

            elif choice == 3:
                col = self._get_column("Enter column to delete: ")
                if col:
                    self.data.drop(columns=col, inplace=True)
                    print("Column deleted successfully.")

            elif choice == 4:
                break
            else:
                print("Invalid choice")

    def handle_missing_values(self):
        if not self._ensure_data_loaded():
            return

        while True:
            print("\nHandle Missing Values")
            print("1. Show rows with missing values")
            print("2. Fill with mean")
            print("3. Drop rows")
            print("4. Replace with specific value")
            print("5. Back")

            choice = self._get_int_choice("Enter choice: ")

            missing = self.data[self.data.isna().any(axis=1)]

            if missing.empty and choice != 5:
                print("No missing values found.")
                continue

            if choice == 1:
                print(missing)

            elif choice == 2:
                self.data.fillna(self.data.mean(numeric_only=True), inplace=True)
                print("Missing numeric values filled with mean.")

            elif choice == 3:
                self.data.dropna(inplace=True)
                print("Rows with missing values dropped.")

            elif choice == 4:
                val = input("Enter replacement value: ")
                self.data.fillna(val, inplace=True)
                print("Missing values replaced.")

            elif choice == 5:
                break
            else:
                print("Invalid choice")

    def descriptive_statistics(self):
        if not self._ensure_data_loaded():
            return

        while True:
            print("\nData Analysis")
            print("1. Search record")
            print("2. Conditional filter")
            print("3. Sort")
            print("4. Aggregations")
            print("5. Descriptive stats")
            print("6. Back")

            choice = self._get_int_choice("Enter choice: ")

            if choice == 1:
                col = self._get_column("Enter column: ")
                if col:
                    val = input("Enter value: ")
                    print(self.data[self.data[col] == val])

            elif choice == 2:
                col = self._get_column("Enter column: ", True)
                if col:
                    op = input("Operator (>, <): ")
                    val = float(input("Enter value: "))
                    if op == ">":
                        print(self.data[self.data[col] > val])
                    elif op == "<":
                        print(self.data[self.data[col] < val])
                    else:
                        print("Invalid operator")

            elif choice == 3:
                col = self._get_column("Enter column to sort: ")
                if col:
                    print(self.data.sort_values(by=col))

            elif choice == 4:
                print("Sum:\n", self.data.sum(numeric_only=True))
                print("Mean:\n", self.data.mean(numeric_only=True))
                print("Max:\n", self.data.max(numeric_only=True))
                print("Min:\n", self.data.min(numeric_only=True))

            elif choice == 5:
                print(self.data.describe())
                print("Std:\n", self.data.std(numeric_only=True))
                print("Var:\n", self.data.var(numeric_only=True))
                print("Quantiles:\n", self.data.quantile(numeric_only=True))

            elif choice == 6:
                break
            else:
                print("Invalid choice")

    def visualize_data(self):
        if not self._ensure_data_loaded():
            return

        while True:
            print("\nVisualization")
            print("1. Bar")
            print("2. Line")
            print("3. Scatter")
            print("4. Pie")
            print("5. Histogram")
            print("6. Stack")
            print("7. Back")

            choice = self._get_int_choice("Enter choice: ")

            if choice in {1, 2, 3, 6}:
                x = self._get_column("X-axis: ")
                y = self._get_column("Y-axis: ", True)
                if not x or not y:
                    continue

            if choice == 1:
                plt.bar(self.data[x], self.data[y])
            elif choice == 2:
                plt.plot(self.data[x], self.data[y])
            elif choice == 3:
                plt.scatter(self.data[x], self.data[y])
            elif choice == 4:
                col = self._get_column("Category column: ")
                val = self._get_column("Value column: ", True)
                if col and val:
                    self.data.groupby(col)[val].sum().plot.pie(autopct="%0.2f%%")
            elif choice == 5:
                col = self._get_column("Column: ", True)
                if col:
                    plt.hist(self.data[col], bins=10)
            elif choice == 6:
                plt.stackplot(self.data[x], self.data[y])
            elif choice == 7:
                break
            else:
                print("Invalid choice")
                continue

            plt.title("Visualization")
            plt.tight_layout()
            self._show_plot()

    def save_visualization(self):
        name = input("Enter filename (e.g., plot.png): ")
        plt.savefig(name)
        print("Visualization saved successfully.")

    # ---------- Main Loop ----------
    def run(self):
        while True:
            print("\nData Analysis & Visualization")
            print("1. Load Dataset")
            print("2. Explore Data")
            print("3. DataFrame Operations")
            print("4. Handle Missing Data")
            print("5. Descriptive Statistics")
            print("6. Visualization")
            print("7. Save Plot")
            print("8. Exit")

            choice = self._get_int_choice("Enter choice: ")

            actions = {
                1: self.load_data,
                2: self.explore_data,
                3: self.dataframe_operations,
                4: self.handle_missing_values,
                5: self.descriptive_statistics,
                6: self.visualize_data,
                7: self.save_visualization,
                8: exit
            }

            action = actions.get(choice)
            action() if action else print("Invalid choice")


if __name__ == "__main__":
    SalesDataAnalyzer().run()
