# NumPy Analyzer

## Project Objective
Develop a **NumPy Analyzer** that integrates NumPy functionalities with **Object-Oriented Programming (OOP)** principles.  
This toolkit allows users to perform common data operations, statistical analyses, and mathematical computations on datasets using NumPy arrays through a simple menu-driven interface.

## Features Implemented

### 1. Class and Object Structure
- Class name: `DataAnalytics`
- All functionalities are encapsulated inside this class.

### 2. Array Management
- Create **1D, 2D, and 3D** arrays
- Indexing and Slicing
- Combining arrays (vertical / horizontal stack)
- Splitting arrays

### 3. Mathematical Operations
- Element-wise Addition, Subtraction, Multiplication, Division
- Dot Product / Matrix Multiplication (for 2D arrays)

### 4. Search, Sort and Filter
- Search for a specific value
- Sort in ascending or descending order
- Filter values based on conditions (greater than, less than, equal to)

### 5. Aggregating & Statistical Functions
- Sum, Mean, Median, Standard Deviation, Variance
- Minimum and Maximum
- Percentiles
- Correlation coefficient between two arrays

### 6. Object-Oriented Programming (OOP) Features
- Constructor (`__init__`) for initializing arrays
- Encapsulation using private attributes (`_array`) and private methods
- `@classmethod` → `create_from_list()`
- `@staticmethod` → `welcome_message()`

### 7. User Interface
- Complete **menu-driven console interface**
- Option to exit the program cleanly

## How to Run the Project

1. Make sure you have Python installed (3.8 or higher recommended).
2. Install the required library:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the program:
   ```bash
   python numpy_analyzer.py
   ```

## Assumptions Made
- User always enters valid numeric values when asked for array elements.
- For combining arrays, the second array is reshaped to be compatible whenever possible.
- Sorting of 2D arrays is performed row-wise by default.
- Correlation requires both arrays to have the same number of elements.
- The program is designed for educational / beginner level use.

## Project Structure
```
NumPy-Analyzer/
├── numpy_analyzer.py     # Main program (class + menu)
├── requirements.txt      # Dependencies
└── README.md             # This file
```

## Author
[Your Name]

## Note
This project is original work created for educational purposes. No code has been copied from any external source.
