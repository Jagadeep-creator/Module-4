# 🔤 Dictionary-Python Program to Sort a Dictionary by Keys and Values

This Python program demonstrates how to sort a dictionary:
- Alphabetically by keys
- Alphabetically by values

---

## 🎯 Aim

To write a Python program that sorts a dictionary's:
- Keys in alphabetical order
- Values in alphabetical order

---

## 🧠 Algorithm

1. **Start the program.**
2. **Define** a dictionary with key-value pairs.
3. **Sort by Keys**:
   - Use `sorted(dictionary.items())`
   - Convert the result to a dictionary using `dict()`
4. **Sort by Values**:
   - Use `sorted(dictionary.items(), key=lambda item: item[1])`
   - Convert the result to a dictionary using `dict()`
5. **Display** the original and sorted dictionaries.
6. **End the program.**

---

## 🧪Program

```python
my_dict = {'banana': 'yellow', 'apple': 'red', 'cherry': 'maroon', 'date': 'brown'}
print("Original dictionary:", my_dict)
sorted_by_keys = dict(sorted(my_dict.items()))
print("Sorted by keys:", sorted_by_keys)
sorted_by_values = dict(sorted(my_dict.items(), key=lambda item: item[1]))
print("Sorted by values:", sorted_by_values)
```

## Sample Output

```text
PS C:\Python-Lab-Record\Module-4> python Question-3.py
Original dictionary: {'banana': 'yellow', 'apple': 'red', 'cherry': 'maroon', 'date': 'brown'}
Sorted by keys: {'apple': 'red', 'banana': 'yellow', 'cherry': 'maroon', 'date': 'brown'}
Sorted by values: {'date': 'brown', 'cherry': 'maroon', 'apple': 'red', 'banana': 'yellow'}
```

![Output Screenshot](screenshots/Question-3.png)

## Result

Thus, the Python program has been written and executed successfully.
