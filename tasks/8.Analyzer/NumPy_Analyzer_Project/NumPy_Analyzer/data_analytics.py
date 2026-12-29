import numpy as np


class DataAnalytics:

    def __init__(self, array=None):
        # Private attribute: the current array is stored inside the object.
        self.__array = array

    def set_array(self, array):
        self.__array = np.array(array)

    def get_array(self):
        return self.__array

    def create_array(self, shape, values):
        self.__array = np.array(values).reshape(shape)
        return self.__array

    def indexing(self, indexes):
        if self.__array is None:
            raise ValueError("Please create an array first.")
        return self.__array[tuple(indexes)]

    def slicing(self, ranges):
        if self.__array is None:
            raise ValueError("Please create an array first.")

        slices = []
        for start, end in ranges:
            slices.append(slice(start, end))

        return self.__array[tuple(slices)]

    def concatenate(self, second_array, axis=0):
        if self.__array is None:
            raise ValueError("Please create an array first.")
        return np.concatenate((self.__array, second_array), axis=axis)

    def split_array(self, number):
        if self.__array is None:
            raise ValueError("Please create an array first.")
        return np.array_split(self.__array, number, axis=0)

    def mathematical_operation(self, second_array, operation):
        if self.__array is None:
            raise ValueError("Please create an array first.")

        if operation == 1:
            return self.__array + second_array
        elif operation == 2:
            return self.__array - second_array
        elif operation == 3:
            return self.__array * second_array
        elif operation == 4:
            if np.any(second_array == 0):
                raise ZeroDivisionError("Division by zero is not allowed.")
            return self.__array / second_array
        elif operation == 5:
            if self.__array.ndim != 2 or second_array.ndim != 2:
                raise ValueError("Dot product requires two 2D arrays.")
            return np.dot(self.__array, second_array)
        elif operation == 6:
            if self.__array.ndim != 2 or second_array.ndim != 2:
                raise ValueError("Matrix multiplication requires two 2D arrays.")
            return np.matmul(self.__array, second_array)
        else:
            raise ValueError("Invalid mathematical operation.")

    def search_value(self, value):
        if self.__array is None:
            raise ValueError("Please create an array first.")
        return np.where(self.__array == value)

    def sort_array(self, order):
        if self.__array is None:
            raise ValueError("Please create an array first.")

        sorted_array = np.sort(self.__array, axis=-1)
        if order == 2:
            sorted_array = np.flip(sorted_array, axis=-1)
        return sorted_array

    def filter_array(self, value, condition):
        if self.__array is None:
            raise ValueError("Please create an array first.")

        if condition == 1:
            return self.__array[self.__array > value]
        elif condition == 2:
            return self.__array[self.__array < value]
        elif condition == 3:
            return self.__array[self.__array == value]
        elif condition == 4:
            return self.__array[self.__array >= value]
        elif condition == 5:
            return self.__array[self.__array <= value]
        else:
            raise ValueError("Invalid filter condition.")

    def aggregate(self, choice):
        if self.__array is None:
            raise ValueError("Please create an array first.")

        if choice == 1:
            return np.sum(self.__array)
        elif choice == 2:
            return np.mean(self.__array)
        elif choice == 3:
            return np.median(self.__array)
        elif choice == 4:
            return np.std(self.__array)
        elif choice == 5:
            return np.var(self.__array)
        elif choice == 6:
            return np.min(self.__array)
        elif choice == 7:
            return np.max(self.__array)
        else:
            raise ValueError("Invalid aggregate choice.")

    def percentile(self, value):
        if self.__array is None:
            raise ValueError("Please create an array first.")
        if value < 0 or value > 100:
            raise ValueError("Percentile must be between 0 and 100.")
        return np.percentile(self.__array, value)

    def correlation(self, second_array):
        if self.__array is None:
            raise ValueError("Please create an array first.")
        if self.__array.ndim != 1 or second_array.ndim != 1:
            raise ValueError("Correlation requires two 1D arrays.")
        if len(self.__array) != len(second_array):
            raise ValueError("Both arrays must have the same number of elements.")
        return np.corrcoef(self.__array, second_array)[0, 1]

    def __check_array(self):
        # Private helper method for internal use.
        if self.__array is None:
            raise ValueError("No array is currently stored.")

    @classmethod
    def from_list(cls, values):
        # Class method: creates an object directly from a Python list.
        return cls(np.array(values))

    @staticmethod
    def array_information(array):
        # Static method: works with an array without needing an object.
        return "Dimensions: " + str(array.ndim) + ", Shape: " + str(array.shape)
