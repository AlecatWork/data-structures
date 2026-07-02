


# Write a function that checks whether a string of brackets is properly balanced using a stack:

def is_balanced(text):
    """Return True if all brackets in text are properly matched.
    Handles: (), [], {}
    """

    stack = []

    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in text:

        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack:
                return False
            top = stack.pop()

            if top != pairs[char]:
                return False   
            
    return len(stack) == 0
    
    # Your code here




# Tests:
print(is_balanced("()"))           # True
print(is_balanced("({[]})"))       # True
print(is_balanced("(]"))           # False
print(is_balanced("([)]"))         # False
print(is_balanced("hello (world)")) # True

