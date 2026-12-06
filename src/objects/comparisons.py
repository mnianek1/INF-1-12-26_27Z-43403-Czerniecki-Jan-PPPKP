class Comparator:
    def is_equal(self, a, b):
        # Check if a is equal to b.
        return a==b

    def is_greater(self, a, b):
        # Check if a is greater than b.
        return a>b

    def is_less(self, a, b):
        # Check if a is less than b.
        return a<b

    def is_between(self, value, lower, upper):
        # Check if value is between lower and upper, including both ends.
        return value>=lower and value<=upper

    def compare(self, a, b):
        # Return whether a is less than, equal to, or greater than b.
        if a==b:
            return "equal"
        if a<b:
            return "less"
        if a>b:
            return "greater"

    def are_all_equal(self, values):
        # Check if all values are the same.
        return len(set(values))<=1

    def max_of_three(self, a, b, c):
        # Return the largest of the three values.
        t=[]
        t.append(a)
        t.append(b)
        t.append(c)            
        return max(t)
