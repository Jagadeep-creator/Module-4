my_dict = {'banana': 'yellow', 'apple': 'red', 'cherry': 'maroon', 'date': 'brown'}
print("Original dictionary:", my_dict)
sorted_by_keys = dict(sorted(my_dict.items()))
print("Sorted by keys:", sorted_by_keys)
sorted_by_values = dict(sorted(my_dict.items(), key=lambda item: item[1]))
print("Sorted by values:", sorted_by_values)
