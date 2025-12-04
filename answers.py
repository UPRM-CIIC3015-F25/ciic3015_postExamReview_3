import math

# ------ 1 -------
def average_salary_by_department(db, department):
    return round(sum(r[4] for r in db if r[2] == department) / len([r for r in db if r[2] == department]), 1)

db = [['Alice', 'Brown', 'HR', 30, 52000],
      ['Bob', 'Smith', 'IT', 25, 60000],
      ['Carol', 'Jones', 'IT', 28, 65000],
      ['David', 'Miller', 'Finance', 40, 72000],
      ['Eve', 'Davis', 'HR', 35, 58000]]

print("This is the result of Average Salary by Department with inputs db=db, department='IT':",
      average_salary_by_department(db, 'IT'))      # 62500.0
print("This is the result of Average Salary by Department with inputs db=db, department='HR':",
      average_salary_by_department(db, 'HR'))      # 55000.0
print("This is the result of Average Salary by Department with inputs db=db, department='Finance':",
      average_salary_by_department(db, 'Finance')) # 72000.0


# ------ 2 -------
def product_of_right_diagonal(matrix):
    return math.prod([matrix[i][len(matrix)-1-i] for i in range(len(matrix))])

m1 = [
    [2,  3,  4],
    [5,  6,  7],
    [8,  9, 10]
]
print("This is the result of Product of Right Diagonal with inputs matrix=m1:",
      product_of_right_diagonal(m1))  # 192

m2 = [
    [1, 2],
    [3, 4]
]
print("This is the result of Product of Right Diagonal with inputs matrix=m2:",
      product_of_right_diagonal(m2))  # 6

m3 = [[10]]
print("This is the result of Product of Right Diagonal with inputs matrix=m3:",
      product_of_right_diagonal(m3))  # 10

m4 = [
    [1,  5,  9],
    [2,  6, 10],
    [3,  7, 11]
]
print("This is the result of Product of Right Diagonal with inputs matrix=m4:",
      product_of_right_diagonal(m4))  # 162


# ------- 3 ----------
def average_grades(exam1, exam2):
    return {s: (exam1.get(s, 0) + exam2.get(s, 0)) / 2.0 for s in set(exam1) | set(exam2)}

ex1a = { 'Alice': 90, 'Bob': 80 }
ex2a = { 'Alice': 70, 'Charlie': 60 }
print("This is the result of Average Grades from Two Exams with inputs exam1=ex1a, exam2=ex2a:",
      average_grades(ex1a, ex2a))  # {'Alice': 80.0, 'Bob': 40.0, 'Charlie': 30.0}

ex1b = { }
ex2b = { 'Alice': 100, 'Bob': 50 }
print("This is the result of Average Grades from Two Exams with inputs exam1=ex1b, exam2=ex2b:",
      average_grades(ex1b, ex2b))  # {'Alice': 50.0, 'Bob': 25.0}

ex1c = { 'Alice': 90, 'Bob': 80 }
ex2c = { }
print("This is the result of Average Grades from Two Exams with inputs exam1=ex1c, exam2=ex2c:",
      average_grades(ex1c, ex2c))  # {'Alice': 45.0, 'Bob': 40.0}


# ------ 4 --------
def most_frequent_start_letter(words):
    return max(set(w[0].lower() for w in words), key=[w[0].lower() for w in words].count)

w1 = ["apple", "apricot", "banana", "avocado", "blueberry", "cherry"]
print("This is the result of Most Frequent Starting Letter with inputs words=w1:",
      most_frequent_start_letter(w1))  # 'a'
w2 = ["dog", "cat", "camel", "duck", "donkey"]
print("This is the result of Most Frequent Starting Letter with inputs words=w2:",
      most_frequent_start_letter(w2))  # 'd'
w3 = ["Elephant", "eagle", "emu", "Falcon", "fox"]
print("This is the result of Most Frequent Starting Letter with inputs words=w3:",
      most_frequent_start_letter(w3))  # 'e'
w4 = ["apple", "banana", "cherry", "date", "apricot", "blueberry"]
print("This is the result of Most Frequent Starting Letter with inputs words=w4:",
      most_frequent_start_letter(w4))  # 'a'


# ----- 5 -------
def unique_word_lengths(words):
    return {len(w) for w in words}

uw1 = {"apple", "banana", "kiwi", "pear"}
print("This is the result of Unique Word Lengths with inputs words=uw1:",
      unique_word_lengths(uw1))  # {4, 5, 6}
uw2 = {"dog", "cat", "elephant", "fox", "wolf"}
print("This is the result of Unique Word Lengths with inputs words=uw2:",
      unique_word_lengths(uw2))  # {3, 4, 8}
uw3 = {"a", "bb", "ccc", "dd", "eee", "f"}
print("This is the result of Unique Word Lengths with inputs words=uw3:",
      unique_word_lengths(uw3))  # {1, 2, 3}
uw4 = {"hello"}
print("This is the result of Unique Word Lengths with inputs words=uw4:",
      unique_word_lengths(uw4))  # {5}
uw5 = set()
print("This is the result of Unique Word Lengths with inputs words=uw5:",
      unique_word_lengths(uw5))  # set()


# ------- 6 -------
def count_unique_words_of_length(word_sets, k):
    return len({w for s in word_sets for w in s if len(w) == k})

cuw1 = [{"apple", "banana", "kiwi"}, {"pear", "plum", "kiwi"}]; k1 = 4
print("This is the result of Count Unique Words of Length k with inputs word_sets=cuw1, k=4:",
      count_unique_words_of_length(cuw1, k1))  # 3

cuw2 = [{"dog", "cat", "mouse"}, {"elephant", "dog", "fox"}]; k2 = 3
print("This is the result of Count Unique Words of Length k with inputs word_sets=cuw2, k=3:",
      count_unique_words_of_length(cuw2, k2))  # 3

cuw3 = [{"a", "bb", "ccc"}, {"dd", "eee", "f"}]; k3 = 2
print("This is the result of Count Unique Words of Length k with inputs word_sets=cuw3, k=2:",
      count_unique_words_of_length(cuw3, k3))  # 2

cuw4 = [{"hello"}, {"world"}]; k4 = 5
print("This is the result of Count Unique Words of Length k with inputs word_sets=cuw4, k=5:",
      count_unique_words_of_length(cuw4, k4))  # 2

cuw5 = []; k5 = 3
print("This is the result of Count Unique Words of Length k with inputs word_sets=cuw5, k=3:",
      count_unique_words_of_length(cuw5, k5))  # 0


# ----- 7 -------
def sum_even_to_n(n):
    return 0 if n < 2 else n + sum_even_to_n(n - 2) if n % 2 == 0 else sum_even_to_n(n - 1)

print("This is the result of Sum of Even Numbers Recursively with inputs n=6:",
      sum_even_to_n(6))   # 12
print("This is the result of Sum of Even Numbers Recursively with inputs n=10:",
      sum_even_to_n(10))  # 30
print("This is the result of Sum of Even Numbers Recursively with inputs n=1:",
      sum_even_to_n(1))   # 0
print("This is the result of Sum of Even Numbers Recursively with inputs n=0:",
      sum_even_to_n(0))   # 0
print("This is the result of Sum of Even Numbers Recursively with inputs n=15:",
      sum_even_to_n(15))  # 56


# ----- 8 ------
def product_lists_recursive(list1, list2):
    return [] if not list1 else [list1[0] * list2[0]] + product_lists_recursive(list1[1:], list2[1:])

plr1a, plr1b = [1, 2, 3], [4, 5, 6]
print("This is the result of Product of Corresponding Elements Recursively with inputs list1=plr1a, list2=plr1b:",
      product_lists_recursive(plr1a, plr1b))  # [4, 10, 18]

plr2a, plr2b = [0, 2, -3], [5, 0, 2]
print("This is the result of Product of Corresponding Elements Recursively with inputs list1=plr2a, list2=plr2b:",
      product_lists_recursive(plr2a, plr2b))  # [0, 0, -6]

plr3a, plr3b = [7], [8]
print("This is the result of Product of Corresponding Elements Recursively with inputs list1=plr3a, list2=plr3b:",
      product_lists_recursive(plr3a, plr3b))  # [56]

plr4a, plr4b = [], []
print("This is the result of Product of Corresponding Elements Recursively with inputs list1=plr4a, list2=plr4b:",
      product_lists_recursive(plr4a, plr4b))  # []

plr5a, plr5b = [1, 2, 3, 4], [2, 3, 4, 5]
print("This is the result of Product of Corresponding Elements Recursively with inputs list1=plr5a, list2=plr5b:",
      product_lists_recursive(plr5a, plr5b))  # [2, 6, 12, 20]


# ------ 9 --------
def rotate_matrix_90(matrix):
    return [list(r) for r in zip(*matrix[::-1])]

rm1 = [
    [1, 2],
    [3, 4]
]
print("This is the result of Rotate Square Matrix 90 Degrees Clockwise with inputs matrix=rm1:",
      rotate_matrix_90(rm1))  # [[3, 1], [4, 2]]

rm2 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("This is the result of Rotate Square Matrix 90 Degrees Clockwise with inputs matrix=rm2:",
      rotate_matrix_90(rm2))  # [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

rm3 = [[1]]
print("This is the result of Rotate Square Matrix 90 Degrees Clockwise with inputs matrix=rm3:",
      rotate_matrix_90(rm3))  # [[1]]

rm4 = [
    [1,  2,  3,  4],
    [5,  6,  7,  8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]
print("This is the result of Rotate Square Matrix 90 Degrees Clockwise with inputs matrix=rm4:",
      rotate_matrix_90(rm4))  # [[13, 9, 5, 1], [14, 10, 6, 2], [15, 11, 7, 3], [16, 12, 8, 4]]