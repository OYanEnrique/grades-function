# 📈 Class Grades Analyzer

A script that demonstrates a powerful and flexible function, `grades()`. This function can take any number of student grades and return a dictionary containing a complete statistical analysis, including an optional overall status for the class.

## Features

* **Variable Arguments (`*args`)**: The function can analyze any number of grades passed to it.
* **Comprehensive Analysis**: It calculates the total number of grades, the highest grade, the lowest grade, and the class average.
* **Optional Status**: An optional keyword argument `status` (defaults to `True`) controls whether the function also determines the overall class situation ('Good', 'Reasonable', or 'Bad') based on the average.
* **Well-Documented**: Includes a docstring explaining its parameters and return value.

## How to Use

The script can be run directly to see a predefined example. The `grades()` function is designed to be reusable in other projects.

### 1. Run the Default Script

```sh
python grades_function.py
```

**Output:**
```
Reasonable
{'total': 3, 'greater': 10.0, 'lower': 1.5, 'average': 5.666666666666667, 'status': 'Reasonable'}
```

### 2. Using the function

You can call the function with different parameters to see its flexibility.

```python
# Get the analysis with the status (default)
response = grades(9.5, 8.0, 7.5, status=True)
print(response)
# Output: {'total': 3, 'greater': 9.5, 'lower': 7.5, 'average': 8.33..., 'status': 'Good'}

# Get the analysis without the status
response = grades(4.0, 3.5, 5.0, status=False)
print(response)
# Output: {'total': 3, 'greater': 5.0, 'lower': 3.5, 'average': 4.16...}
```
