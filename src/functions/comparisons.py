def is_equal(a, b):
    # Check if a is equal to b.
    return a==b


def is_greater(a, b):
    # Check if a is greater than b.
    return a>b


def is_less(a, b):
    # Check if a is less than b.
    return a<b


def is_between(value, lower, upper):
    # Check if value is between lower and upper, including both ends.
    return value>=lower and value<=upper
        


def compare(a, b):
    # Return whether a is less than, equal to, or greater than b.
    if a==b:
        return "equal"
    if a<b:
        return "less"
    if a>b:
        return "greater"


def are_all_equal(values):
    # Check if all values are the same.
    return len(set(values))<=1


def max_of_three(a, b, c):
    t=[]
    t.append(a)
    t.append(b)
    t.append(c)
    return max(t)
