# Rules for naming variables:

# 1. Variable names must start with a letter or an underscore (_). They cannot start with a number.

name = "John"                # ✅ is valid
_age = 30                    # ✅ is valid
# 12birthday = "2025"        # ❌ not invalid

# 2. Variable names can contain letters, numbers, and underscores.

my_variable = "Hello"        # ✅ is valid
myVar123 = 42                # ✅ is valid
# my-variable = "World"      # ❌ not valid

# 3. Variable names cannot contain spaces or special characters (except for underscores).

# my variable = "Python"      # ❌ not valid

# 4. Variable names are case-sensitive (e.g., `myVar` and `myvar` are different).

Ash = 12
ash = 24                  # both are different variables

# 5. Avoid using Python reserved keywords as variable names (e.g., `if`, `else`, `while`, etc.).

# while = "loop"            # ❌ not valid

# 6. Use descriptive names that indicate the purpose of the variable.