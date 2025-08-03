# Python Basics
**CONTENT**
1. output.py
2. naming_variables.py
3. datatypes.py
4. user_input.py
5. type_conversion.py

---

## Using Print Function
We use `Print()` to print anything in Python

```
# output a string
print("Hello, World!")
print("This is my first Python program.")

# output a number
print(2025)
```

---

## Variables and Data Types

### Variables 
- A variable is a name that refers to a value which is stored in the memory.
- For understanding, a labeled box holds something — we can open the box, use the item inside, or replace it with something else.
- **Syntax**
`variable_name = value`

**Example :-** 
```
name = "Ash"          # a string
age = 10              # an integer
height = 5.7          # a float
is_student = True     # a boolean
```

---

### Rules For Naming Variables

1. A variable name must start with a letter or an underscore (_).
2. It cannot start with a number.
3. It can only contain letters, numbers, and underscores.
4. It cannot use Python keywords like if, while, class, etc.
5. There should not be spaces in variable names.

---

## Data Types in Python

### Integers (int)
- Represents whole numbers, positive or negative, without a decimal point.
- Used for counting, indexing, or calculations requiring exact numbers.
- **Example : 5, -42, 0**

### Floating-Point (float)
- Represents numbers with a decimal point or in exponential notation.
- Used for precise calculations, measurements, or continuous values.
- **Example: 3.14, -0.001, 2e3 (2000.0)**

### String (str)
- Represents a sequence of characters enclosed in single ('), double ("), or triple quotes (''' or """).
- Used for text manipulation, labels, or storing textual data.
- **Example: "hello", 'Python', """multiline text"""**

### Boolean (bool)
- Represents logical values: True or False.
- Used in conditional statements and logical operations.

### List (list)
- An ordered, mutable collection of items, which can be of different data types.
- Used for storing sequences, iterating, or dynamic data manipulation.
- **Example: [1, 2, 3, 4, 5]**

### Tuple (tuple)
- An ordered, immutable collection of items, which can be of different data types.
- Used for fixed collections or when data shouldn’t be modified.
- **Example: (1, "apple", 3.14)**

### Set (set)
- An unordered collection of unique, immutable items.
- Used for removing duplicates or performing mathematical set operations (e.g., union, intersection).
- **Example: {1, 2, 3}, set([1, 2, 2]) (results in {1, 2})**

### Dictionary (dict)
- An unordered collection of key-value pairs, where keys are unique and immutable.
- Used for mapping relationships or storing structured data.
- **Example: {"name": "Alice", "age": 25}**

### NoneType (none)
- Represents the absence of a value or a null value.
- Used to signify undefined or uninitialized variables.
- **Example: None**

### Complex Number (complex)
- Represents numbers with a real and imaginary part, expressed as a + bj, where a is the real part, b is the imaginary part, and j is the imaginary unit.
- Used in scientific computations, engineering, or calculations involving imaginary numbers (e.g., electrical engineering or signal processing).
- Supports arithmetic operations like addition, subtraction, multiplication, and division.
- **Example: 3 + 4j, -2.5 + 0j**

### Bytes (bytes)
- Represents an immutable sequence of bytes (integers from 0 to 255), typically used for binary data.
- Used for handling raw binary data, such as reading/writing files in binary mode or network communication.
- Created using the b prefix or bytes() constructor; immutable, so it cannot be modified after creation.
- **Example: b"hello", bytes([65, 66, 67]) (represents b"ABC")**

### Bytearray (bytearray)
- Represents a mutable sequence of bytes (integers from 0 to 255), similar to bytes but modifiable.
- Used when binary data needs to be modified, such as in-place editing of binary file content or protocol buffers.
- Supports methods like append(), extend(), or direct index assignment.
- **Example: bytearray(b"hello"), bytearray([65, 66, 67])**

### Memory View (memoryview)
- Represents a memory-efficient view of an object’s buffer (like bytes, bytearray, or arrays) without copying the underlying data.
- Used for efficient manipulation of large binary data, such as slicing or accessing parts of data in memory-intensive applications (e.g., image processing or network protocols).
- Allows direct access to the memory buffer, reducing overhead compared to copying.
- **Example: memoryview(b"hello"), memoryview(bytearray([65, 66, 67]))**

### Frozen set (frozenset)
- Represents an immutable, unordered collection of unique items, similar to a set but cannot be modified after creation.
- Used as dictionary keys or in situations where an immutable set is required for consistency or hashing.
- Supports set operations like union, intersection, and difference, but not methods that modify the set (e.g., add() or remove()).
- **Example: frozenset([1, 2, 3]), frozenset({"a", "b"})**

### Range (range)
- Represents an immutable sequence of numbers, typically used for looping a specific number of times.
- Used in for loops or to generate sequences of numbers efficiently without storing the entire list in memory.
- Created with range(start, stop, step), where stop is exclusive, and the sequence is memory-efficient due to lazy evaluation.
- **Example: range(5) (generates 0, 1, 2, 3, 4), range(1, 10, 2) (generates 1, 3, 5, 7, 9)**

---

## Checking Data Types
We use `type()` to check the datatype of the variables.
```
print(type(10))         # Output: <class 'int'>
print(type("Hello"))    # Output: <class 'str'>
```

---

## Taking User Input (input())
- In Python, you can take user input using the `input()` function, which captures data from the user as a string.
- The `input([prompt])` function prompts the user to enter data via the console and returns the input as a string.
- Input is always returned as a str (string), so type conversion is needed for other data types (e.g., int, float).
- Example
`name = input("Enter your name: ")`
`print(f"Hello, {name}!")`

---

## Type Conversion
- Type conversion in Python refers to the process of converting a value from one data type to another.

## 1. Implicit Type Conversion
- Python automatically converts one data type to another to prevent data loss or ensure compatibility during operations.
- It typically happen during arithmetic operations or comparisons involving compatible types.
- **Example**
```
x = 5               # int
y = 2.5             # float
result = x + y      # Python converts x(5.0) before adding
print(result)       # Output: 7.5 // float type
```

## 2. Explicit Type Conversion (Type Casting)
- The programmer manually converts a value to a specific data type using built-in functions like `int(), str(), float(), etc.`