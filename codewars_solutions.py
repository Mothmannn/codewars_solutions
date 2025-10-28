# 8 kyu - Even or Odd
def even_or_odd(number):
  if number % 2 == 0:
    return "Even"
  else:
    return "Odd"
  
# 8 kyu - Convert int to str
def number_to_string(num):
    return str(num)

#8 kyu - Remove spaces
def no_space(x):
    split = x.split()
    join = split = "".join(split)
    return join

# 7 kyu - Vowel Count
def get_count(sentence):
    count = 0
    vowels = "aeiou"
    for char in sentence:
        if char in vowels:
            count += 1
    return count