import unicodedata
from collections import Counter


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
        if '0' <= s[ptr] <= '9':
            result.append('[')
            while ptr < len(s) and '0' <= s[ptr] <= '9':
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

print(bracket_digit_runs('abc123def45'))
print('len of unicode')
a = '\u00e9'
print(len(a))
b = 'e\u0301'
print(len(b))
print(a == b)

a = unicodedata.normalize('NFC', a)
b = unicodedata.normalize('NFC', b)
print('normalize')
print(len(a))
print(len(b))
print(a == b)
print('Done normalize')


text = 'Aé🙂'
print('length of unicode and then encoding with utf-8 and [1]')
print(len(text))
print(len(text.encode('utf-8')))
print(text.encode('utf-8')[1])

print('ignore')
print('²'.isdigit())
print('0' <= '²' <= '9')


def first_unique_index(s: str) -> int:
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    for i, char in enumerate(s):
        if freq[char] == 1:
            return i
    return -1


print(first_unique_index('🙂a🙂'))


def unicode_frequency_report(text: str) -> dict:
    result = {
        "normalized": None,       # normalized string
        "codepoints": None,       # integer
        "utf8_bytes": None,       # integer
        "counts": None,           # dictionary: character -> count
        "first_unique": None,      # string of length 1, or None
    }

    text_cf = text.casefold()
    text_cf_norm = unicodedata.normalize('NFC', text_cf)
    freq_counter = Counter(text_cf_norm)
    first_unique = None
    for char in text_cf_norm:
        if freq_counter[char] == 1:
            first_unique = char
            break
    result['utf8_bytes'] = len(text_cf_norm.encode('utf-8'))
    result['counts'] = freq_counter
    result['codepoints'] = len(text_cf_norm)
    result['first_unique'] = first_unique
    result['normalized'] = text_cf_norm

    return result


print(unicode_frequency_report(""))

"""
The code above follows the transformation order outlined in the description. I use the Counter function from collections
to create a frequency counter hash map. I find the first unique code point that occurs exactly once by looping through
the normalized string and checking if it the current code point has a key value pair such that its value is equal to 1. 
I found the utf-8 byte count by taking the length of the normalized text in encoded format. The time complexity is O(n) 
where n is the size of the input string and the space complexity is O(k) where k is the size of the result dictionary. However,
we know that the result dictionary will always have length of 5 so space complexity is O(1).

Why is the overall auxiliary space complexity O(n) despite the returned dictionary containing 
exactly five keys? Identify 
the major allocations and their individual space requirements.

This is because even though the length of the outer auxiliary datastructure can be static, data structures inside of that 
static structure can have unbounded length and scale with the input string size. I forgot to consider that the freq_count hash map
size can scale with the size of the input string so it will be O(n) space complexity.

Can ord(char) ever return a negative Unicode code point? Explain how a negative list index 
could arise when implementing a character-frequency array.

No, ord(char) can never reutrn a negative unicode code point. My confusion or oversight was in the 
fact that coming up with an index based off of two unicode code points can cause the index to be in the negatives 
or be greater than the size of the fixed-sized array. You can received a negative list index 
from doing something like ord('A') - ord('a').

"""
