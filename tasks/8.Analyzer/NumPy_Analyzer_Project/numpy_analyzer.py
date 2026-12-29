"""
Project: NumPy Analyzer
A beginner-friendly NumPy toolkit using Object-Oriented Programming (OOP).
"""

import numpy as np


class DataAnalytics:
    """
    Main class that encapsulates all NumPy array operations.
    """

    def __init__(self, array=None):
        """Constructor - initializes the array (can be empty at start)."""
        self._array = np.array(array) if array is not None else None   # private attribute (encapsulation)

    # ============================================================
    # STATIC & CLASS METHODS (as required)
    # ============================================================

    @staticmethod
    def welcome_message():
        """Static method - does not need the class or object."""
        print("=" * 50)
        print("Welcome to the NumPy Analyzer!")
        print("=" * 50)

    @classmethod
    def create_from_list(cls, data):
        """Class method - alternative way to create an object."""
        return cls(data)

    # ============================================================
    # PRIVATE HELPER METHODS (encapsulation)
    # ============================================================

    def _check_array_exists(self):
        """Private method - checks if an array is already created."""
        if self._array is None:
            print("⚠ No array found! Please create an array first.")
            return False
        return True

    def _print_array(self, title="Current Array"):
        """Private method - pretty print the array."""
        print(f"\n{title}:")
        print(self._array)

    # ============================================================
    # 1. ARRAY CREATION
    # ============================================================

    def create_array(self):
        """Create 1D, 2D or 3D array based on user choice."""
        print("\nSelect the type of array to create:")
        print("1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                elements = input("Enter elements separated by space: ").split()
                self._array = np.array([float(x) for x in elements])
                print("\nArray created successfully:")
                print(self._array)

            elif choice == "2":
                rows = int(input("Enter the number of rows: "))
                cols = int(input("Enter the number of columns: "))
                total = rows * cols
                elements = input(f"Enter {total} elements separated by space: ").split()
                if len(elements) != total:
                    print("Wrong number of elements! Please try again.")
                    return
                self._array = np.array([float(x) for x in elements]).reshape(rows, cols)
                print("\nArray created successfully:")
                print(self._array)

            elif choice == "3":
                depth = int(input("Enter depth (number of 2D layers): "))
                rows = int(input("Enter the number of rows: "))
                cols = int(input("Enter the number of columns: "))
                total = depth * rows * cols
                elements = input(f"Enter {total} elements separated by space: ").split()
                if len(elements) != total:
                    print("Wrong number of elements! Please try again.")
                    return
                self._array = np.array([float(x) for x in elements]).reshape(depth, rows, cols)
                print("\nArray created successfully:")
                print(self._array)

            else:
                print("Invalid choice!")
        except ValueError:
            print("Invalid input! Please enter numbers only.")

    # ============================================================
    # 2. INDEXING & SLICING
    # ============================================================

    def indexing_slicing(self):
        if not self._check_array_exists():
            return

        self._print_array("Original Array")
        print("\nChoose an operation:")
        print("1. Indexing (get a specific element)")
        print("2. Slicing")
        print("3. Go Back")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                if self._array.ndim == 1:
                    idx = int(input("Enter index: "))
                    print("Element:", self._array[idx])
                elif self._array.ndim == 2:
                    r = int(input("Enter row index: "))
                    c = int(input("Enter column index: "))
                    print("Element:", self._array[r, c])
                else:
                    d = int(input("Enter depth index: "))
                    r = int(input("Enter row index: "))
                    c = int(input("Enter column index: "))
                    print("Element:", self._array[d, r, c])

            elif choice == "2":
                if self._array.ndim == 1:
                    start = input("Enter start index (or press Enter for 0): ") or "0"
                    end = input("Enter end index (or press Enter for end): ") or None
                    start = int(start)
                    end = int(end) if end else None
                    print("Sliced Array:", self._array[start:end])
                else:
                    # For 2D / 3D we keep it simple - row and column range
                    print("Enter row range (start:end) e.g. 0:2")
                    row_range = input("Row range: ").strip()
                    print("Enter column range (start:end) e.g. 1:3")
                    col_range = input("Column range: ").strip()

                    r_start, r_end = map(int, row_range.split(":"))
                    c_start, c_end = map(int, col_range.split(":"))

                    if self._array.ndim == 2:
                        sliced = self._array[r_start:r_end, c_start:c_end]
                    else:
                        sliced = self._array[:, r_start:r_end, c_start:c_end]

                    print("\nSliced Array:")
                    print(sliced)
            else:
                return
        except Exception as e:
            print("Error during indexing/slicing:", e)

    # ============================================================
    # 3. COMBINE & SPLIT
    # ============================================================

    def combine_split(self):
        if not self._check_array_exists():
            return

        print("\nChoose an option:")
        print("1. Combine Arrays")
        print("2. Split Array")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                print("\nHow do you want to combine?")
                print("1. Vertical Stack (one under another)")
                print("2. Horizontal Stack (side by side)")
                way = input("Enter choice: ").strip()

                elements = input("Enter elements of the second array (same total size, space separated): ").split()
                second = np.array([float(x) for x in elements])

                # Reshape second array to match original shape if possible
                if second.size == self._array.size:
                    second = second.reshape(self._array.shape)
                else:
                    # Try to make it 2D with same number of columns
                    if self._array.ndim == 2:
                        cols = self._array.shape[1]
                        if second.size % cols == 0:
                            second = second.reshape(-1, cols)
                        else:
                            print("Cannot reshape second array to match. Please check sizes.")
                            return

                if way == "1":
                    result = np.vstack((self._array, second))
                    print("\nCombined Array (Vertical Stack):")
                else:
                    result = np.hstack((self._array, second))
                    print("\nCombined Array (Horizontal Stack):")

                print(result)
                # Optionally update the main array
                update = input("\nDo you want to keep this as the new main array? (y/n): ").lower()
                if update == "y":
                    self._array = result
                    print("Main array updated!")

            elif choice == "2":
                if self._array.ndim == 1:
                    parts = int(input("Into how many equal parts do you want to split? "))
                    result = np.array_split(self._array, parts)
                else:
                    axis = int(input("Split along which axis? (0 = rows, 1 = columns): "))
                    parts = int(input("Into how many parts? "))
                    result = np.array_split(self._array, parts, axis=axis)

                print("\nSplit Arrays:")
                for i, arr in enumerate(result):
                    print(f"Part {i+1}:")
                    print(arr)
            else:
                print("Invalid choice!")
        except Exception as e:
            print("Error during combine/split:", e)

    # ============================================================
    # 4. MATHEMATICAL OPERATIONS
    # ============================================================

    def mathematical_operations(self):
        if not self._check_array_exists():
            return

        self._print_array("Original Array")
        print("\nChoose a mathematical operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Dot Product / Matrix Multiplication (for 2D)")
        choice = input("Enter your choice: ").strip()

        try:
            if choice in ["1", "2", "3", "4"]:
                elements = input(f"Enter same-size array elements ({self._array.size} elements separated by space): ").split()
                second = np.array([float(x) for x in elements]).reshape(self._array.shape)

                if choice == "1":
                    result = self._array + second
                    op_name = "Addition"
                elif choice == "2":
                    result = self._array - second
                    op_name = "Subtraction"
                elif choice == "3":
                    result = self._array * second
                    op_name = "Multiplication"
                else:
                    result = self._array / second
                    op_name = "Division"

                print(f"\nResult of {op_name}:")
                print(result)

            elif choice == "5":
                if self._array.ndim != 2:
                    print("Dot product / Matrix multiplication works best with 2D arrays.")
                    return
                elements = input("Enter elements of second 2D array (space separated): ").split()
                # Try to form a compatible matrix
                cols = self._array.shape[1]
                if len(elements) % cols != 0:
                    print("Number of elements must be multiple of columns of first array.")
                    return
                rows2 = len(elements) // cols
                second = np.array([float(x) for x in elements]).reshape(rows2, cols)
                # For proper matrix multiplication we need second shape (cols, something)
                # So we will do matrix multiplication if possible, else element-wise note
                try:
                    result = np.dot(self._array, second.T)   # simple useful version
                    print("\nResult of Matrix Multiplication (dot):")
                    print(result)
                except Exception:
                    print("Shapes not compatible for matrix multiplication. Try again with correct sizes.")
            else:
                print("Invalid choice!")
        except Exception as e:
            print("Error during mathematical operation:", e)

    # ============================================================
    # 5. SEARCH, SORT, FILTER
    # ============================================================

    def search_sort_filter(self):
        if not self._check_array_exists():
            return

        self._print_array("Original Array")
        print("\nChoose an option:")
        print("1. Search a value")
        print("2. Sort the array")
        print("3. Filter values")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                value = float(input("Enter the value to search: "))
                positions = np.where(self._array == value)
                if len(positions[0]) > 0:
                    print(f"Value {value} found at positions: {list(zip(*positions))}")
                else:
                    print(f"Value {value} not found in the array.")

            elif choice == "2":
                order = input("Sort in ascending (a) or descending (d)? ").lower()
                if self._array.ndim == 1:
                    sorted_arr = np.sort(self._array)
                    if order == "d":
                        sorted_arr = sorted_arr[::-1]
                else:
                    # Sort row-wise by default
                    sorted_arr = np.sort(self._array, axis=1)
                    if order == "d":
                        sorted_arr = np.flip(sorted_arr, axis=1)
                    print("(Sorting applied row-wise)")

                print("\nSorted Array:")
                print(sorted_arr)

            elif choice == "3":
                print("Filter options:")
                print("1. Values greater than a number")
                print("2. Values less than a number")
                print("3. Values equal to a number")
                fchoice = input("Enter choice: ").strip()
                num = float(input("Enter the number: "))

                if fchoice == "1":
                    result = self._array[self._array > num]
                elif fchoice == "2":
                    result = self._array[self._array < num]
                else:
                    result = self._array[self._array == num]

                print("\nFiltered values:")
                print(result)
            else:
                print("Invalid choice!")
        except Exception as e:
            print("Error:", e)

    # ============================================================
    # 6. AGGREGATES & STATISTICS
    # ============================================================

    def aggregates_and_statistics(self):
        if not self._check_array_exists():
            return

        self._print_array("Original Array")
        print("\nChoose an aggregate/statistical operation:")
        print("1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Minimum")
        print("7. Maximum")
        print("8. Percentile")
        print("9. Correlation (needs second array)")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                print("Sum of Array:", np.sum(self._array))
            elif choice == "2":
                print("Mean of Array:", np.mean(self._array))
            elif choice == "3":
                print("Median of Array:", np.median(self._array))
            elif choice == "4":
                print("Standard Deviation:", np.std(self._array))
            elif choice == "5":
                print("Variance:", np.var(self._array))
            elif choice == "6":
                print("Minimum value:", np.min(self._array))
            elif choice == "7":
                print("Maximum value:", np.max(self._array))
            elif choice == "8":
                p = float(input("Enter percentile (0-100): "))
                print(f"{p}th Percentile:", np.percentile(self._array, p))
            elif choice == "9":
                elements = input("Enter elements of second array (same size): ").split()
                second = np.array([float(x) for x in elements])
                if second.size != self._array.size:
                    print("Arrays must have the same number of elements for correlation.")
                    return
                corr = np.corrcoef(self._array.flatten(), second.flatten())[0, 1]
                print("Correlation coefficient:", corr)
            else:
                print("Invalid choice!")
        except Exception as e:
            print("Error:", e)


# ============================================================
# MENU-DRIVEN INTERFACE
# ============================================================

def main():
    DataAnalytics.welcome_message()
    analyzer = DataAnalytics()   # create the object

    while True:
        print("\n" + "=" * 40)
        print("Choose an option:")
        print("1. Create a NumPy Array")
        print("2. Perform Mathematical Operations")
        print("3. Combine or Split Arrays")
        print("4. Search, Sort, or Filter Arrays")
        print("5. Compute Aggregates and Statistics")
        print("6. Indexing & Slicing")
        print("7. Exit")
        print("=" * 40)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            analyzer.create_array()
        elif choice == "2":
            analyzer.mathematical_operations()
        elif choice == "3":
            analyzer.combine_split()
        elif choice == "4":
            analyzer.search_sort_filter()
        elif choice == "5":
            analyzer.aggregates_and_statistics()
        elif choice == "6":
            analyzer.indexing_slicing()
        elif choice == "7":
            print("\nThank you for using the NumPy Analyzer! Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
