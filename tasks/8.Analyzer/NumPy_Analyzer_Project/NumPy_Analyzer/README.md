# NumPy Analyzer

## Project Overview

NumPy Analyzer is a menu-driven Python project that uses NumPy and Object-Oriented Programming (OOP). It allows users to create and manage arrays, perform mathematical operations, search and filter values, and calculate statistical results.

## Requirements

- Python 3
- NumPy

Install NumPy using:

```bash
pip install numpy
```

## How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code or another Python editor.
3. Install NumPy if it is not already installed.
4. Run the following command:

```bash
python main.py
```

## Project Files

| File | Purpose |
|---|---|
| `main.py` | Main menu and program control |
| `data_analytics.py` | `DataAnalytics` class and NumPy operations |
| `array_menu.py` | Array creation, indexing and slicing |
| `math_menu.py` | Mathematical operations |
| `combine_menu.py` | Combining and splitting arrays |
| `search_menu.py` | Searching, sorting and filtering |
| `statistics_menu.py` | Aggregates and statistical operations |

## Features

### Array Management
- Create 1D, 2D and 3D arrays.
- Access array elements using indexing.
- Slice arrays using start and end positions.
- Display array dimensions and shape.

### Mathematical Operations
- Addition, subtraction, element-wise multiplication and division.
- Dot product.
- Matrix multiplication.

### Combining and Splitting
- Concatenate arrays along axis 0.
- Split arrays into a selected number of parts.

### Search, Sort and Filter
- Search for a value and display its index.
- Sort in ascending or descending order.
- Filter using greater than, less than, equal to, greater than or equal to, and less than or equal to.

### Aggregates and Statistics
- Sum, mean, median, standard deviation and variance.
- Minimum and maximum.
- Percentiles.
- Correlation coefficient between two 1D arrays.

## OOP Concepts Used

- **Class:** `DataAnalytics`
- **Object:** An object is created in `main.py` and shared with the menu modules.
- **Constructor:** `__init__()` initializes the array.
- **Encapsulation:** The current array is stored in the private attribute `__array`.
- **Private method:** `__check_array()` is an internal helper method.
- **Class method:** `from_list()` creates an object from a list.
- **Static method:** `array_information()` displays array dimensions and shape.

## Assumptions and Notes

1. The program works with numeric array values.
2. Array dimensions must be positive integers.
3. The number of entered values must match the requested array size.
4. Element-wise mathematical operations use a second array with the same shape as the current array.
5. Dot product and matrix multiplication require two 2D arrays with compatible dimensions.
6. Combining arrays is performed along axis 0, so the other dimensions must match.
7. Splitting uses `numpy.array_split()` along axis 0. It can create parts with different sizes when the array cannot be divided equally.
8. Sorting is performed along the last axis. For a 2D array, this means each row is sorted.
9. Correlation requires two 1D arrays with equal lengths.
10. A zero value in the second array is not allowed for division.

## Learning Purpose

This project is created for learning NumPy, Python modules, menu-driven programming and Object-Oriented Programming.
