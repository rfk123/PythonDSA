

def normalize_labels(text: str) -> str:
    fields = text.split()
    result = []

    for field in fields:
        cleaned = field.lower()
        if cleaned:
            result.append(cleaned)

    return "-".join(result)


"""
normalize_labels("  Hello   WORLD  ")  # "hello-world"
normalize_labels("A\tB\nC")             # "a-b-c"
normalize_labels("   ")                 # ""

Identify at least two problems, including one correctness issue and one potential performance issue. (6 points)

Rewrite the function to satisfy the specification in O(n) time and O(n) auxiliary space. (6 points)

Explain how your changes solve the problems. (3 points)

One problem that I noticed is that the developer is splitting on " ". This is not good and will leave us with extra empty strings in our split list that we dont need.
Instead, do text.split(). This will ultimately help with performance since the developer will not need to run strip on each string. The developer can also
initialize result as an empty list and append valid words (words that arent empty and are all lower case) to the array (O(1) time complexity) and then
return "-".join(result) which will be more efficient than the current approach of continous string concatenation. 

def normalize_labels(text: str) -> str:
    fields = text.split()
    result = []

    for field in fields:
        cleaned = field.lower()
        if cleaned:
            result.append(cleaned)

    return "-".join(result)

I think I may have already explained my fixes to the corectness issue and the performance issue. I am splitting with .split(), 
I have initialized result as an empty list for O(1) appends and the simple possible O(n) join method return, and I got rid of the 
strip method.



"""

print("  Hello   WORLD  ".split())


def bracket_digit_runs(s: str) -> str:
    result = []
    ptr = 0
    while ptr < len(s):
        if s[ptr].isdigit():
            result.append('[')
            while s[ptr].isdigit() and s[ptr]:
                result.append(s[ptr])
                ptr += 1
            result.append(']')
        else:
            result.append(s[ptr])
            ptr += 1
    return "".join(result)


""" 
The time complexity of this algorithm is O(n) where n is the length s. The space complexity is O(m) where m is the length of result.
What I made here is an algorithm where every time we encounter a digit we add a open square bracket to the result array and then
append each digit in the consecutive sequence to the result array until we are out of bounds or have landed on a non digit char. Once done
with the digit loop, I then append a closed square bracket.
"""
