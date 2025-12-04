# ------ 1 -------
"""
Average Salary by Department

Given a database table consisting of a list of records (each record is also a list)
representing data about employees, write a function named
average_salary_by_department(db, department) that returns the average salary among all
employees working in a given department, rounded to one decimal digit.

Each employee record includes:
    - first name
    - last name
    - department
    - age
    - salary

Parameters:
    db: a list of employee records (lists)
    department: string indicating the department of interest

Returns:
    The average salary among all employees in the given department, rounded to one decimal digit.

Example:

    average_salary_by_department(
        db=[['Alice', 'Brown', 'HR', 30, 52000],
            ['Bob', 'Smith', 'IT', 25, 60000],
            ['Carol', 'Jones', 'IT', 28, 65000],
            ['David', 'Miller', 'Finance', 40, 72000],
            ['Eve', 'Davis', 'HR', 35, 58000]],
        department='IT')

Returns:
    (60000 + 65000) / 2 = 62500.0 rounded to one decimal digit by the round function.

Explanation:
    Returns the average of the salaries (60000 and 65000) of employees Bob and Carol,
    since they both work in the "IT" department.

[ESPAÑOL]

Dada una tabla de una base de datos con una lista de records (también listas)
de empleados, escribe una función llamada average_salary_by_department(db, department)
que devuelve el salario promedio entre los empleados que trabajan en un determinado
departamento, redondeado a una cifra decimal.

Cada registro incluye:
    - nombre
    - apellido
    - departamento
    - edad
    - salario

Ejemplo:

    average_salary_by_department(
        db=[['Alice', 'Brown', 'HR', 30, 52000],
            ['Bob', 'Smith', 'IT', 25, 60000],
            ['Carol', 'Jones', 'IT', 28, 65000],
            ['David', 'Miller', 'Finance', 40, 72000],
            ['Eve', 'Davis', 'HR', 35, 58000]],
        department='IT')

Devuelve:
    (60000 + 65000) / 2 = 62500.0

Explicación:
    Devuelve el salario promedio de los empleados Bob y Carol que trabajan en el
    departamento "IT".
"""
def average_salary_by_department(db, department):
    return 0.0 # Dummy return


# Test cases for average_salary_by_department(db, department)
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

"""
Average Salary by Department

Given a database table consisting of a list of records (each record is also a list)
representing data about employees, write a function named
average_salary_by_department(db, department) that returns the average salary among all
employees working in a given department, rounded to one decimal digit.

Each employee record includes:
    - first name
    - last name
    - department
    - age
    - salary

Parameters:
    db: a list of employee records (lists)
    department: string indicating the department of interest

Returns:
    The average salary among all employees in the given department, rounded to one decimal digit.

Example:

    average_salary_by_department(
        db=[['Alice', 'Brown', 'HR', 30, 52000],
            ['Bob', 'Smith', 'IT', 25, 60000],
            ['Carol', 'Jones', 'IT', 28, 65000],
            ['David', 'Miller', 'Finance', 40, 72000],
            ['Eve', 'Davis', 'HR', 35, 58000]],
        department='IT')

Returns:
    (60000 + 65000) / 2 = 62500.0 rounded to one decimal digit by the round function.

Explanation:
    Returns the average of the salaries (60000 and 65000) of employees Bob and Carol,
    since they both work in the "IT" department.

[ESPAÑOL]

Dada una tabla de una base de datos con una lista de records (también listas)
de empleados, escribe una función llamada average_salary_by_department(db, department)
que devuelve el salario promedio entre los empleados que trabajan en un determinado
departamento, redondeado a una cifra decimal.

Cada registro incluye:
    - nombre
    - apellido
    - departamento
    - edad
    - salario

Ejemplo:

    average_salary_by_department(
        db=[['Alice', 'Brown', 'HR', 30, 52000],
            ['Bob', 'Smith', 'IT', 25, 60000],
            ['Carol', 'Jones', 'IT', 28, 65000],
            ['David', 'Miller', 'Finance', 40, 72000],
            ['Eve', 'Davis', 'HR', 35, 58000]],
        department='IT')

Devuelve:
    (60000 + 65000) / 2 = 62500.0

Explicación:
    Devuelve el salario promedio de los empleados Bob y Carol que trabajan en el
    departamento "IT".
"""
def average_salary_by_department(db, department):
    return 0.0 # Dummy return


# Test cases for average_salary_by_department(db, department)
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

"""
Product of Right Diagonal

Given a 2D list of integers matrix, write a function called product_of_right_diagonal(matrix)
that returns the product of all integers located in the right diagonal of the matrix.

The **right diagonal** of a square matrix consists of the elements that run from the **top-right corner**
to the **bottom-left corner**. In other words, for an n×n matrix, the right diagonal includes the elements
at positions (0, n−1), (1, n−2), (2, n−3), …, (n−1, 0).

You can assume:
- The matrix is square (same number of rows and columns).
- All integers are between 1 and 100.

Parameters:
    matrix: A 2D list of integers (square matrix)

Returns:
    The product of all integers along the right diagonal.

Example:

    matrix = [
        [2,  3,  4],
        [5,  6,  7],
        [8,  9, 10]
    ]

Right diagonal elements:
    [4, 6, 8]  (top-right, middle, bottom-left)

Computation:
    4 × 6 × 8 = 192

So the function returns 192.

Explanation:
    The right diagonal starts at the top-right element (matrix[0][2] = 4),
    then continues to matrix[1][1] = 6, and ends at the bottom-left element
    matrix[2][0] = 8.

[ESPAÑOL]

Producto de la Diagonal Derecha

Dada una lista 2D de enteros llamada matrix, escribe una función llamada product_of_right_diagonal(matrix)
que devuelva el producto de todos los enteros que se encuentran en la diagonal derecha de la matriz.

La **diagonal derecha** de una matriz cuadrada consiste en los elementos que van desde la esquina superior derecha
hasta la esquina inferior izquierda. En una matriz n×n, la diagonal derecha incluye los elementos en las posiciones
(0, n−1), (1, n−2), (2, n−3), …, (n−1, 0).

Puedes asumir:
- La matriz es cuadrada (mismo número de filas y columnas).
- Todos los enteros están entre 1 y 100.

Parámetros:
    matrix: Una lista 2D de enteros (matriz cuadrada)

Devuelve:
    El producto de todos los enteros en la diagonal derecha.

Ejemplo:

    matrix = [
        [2,  3,  4],
        [5,  6,  7],
        [8,  9, 10]
    ]

Elementos de la diagonal derecha:
    [4, 6, 8]

Cálculo:
    4 × 6 × 8 = 192

Por lo tanto, la función devuelve 192.
"""
def product_of_right_diagonal(matrix):
    return 0 # Dummy return


# Test Cases for product_of_right_diagonal(matrix)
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


"""
Product of Right Diagonal

Given a 2D list of integers matrix, write a function called product_of_right_diagonal(matrix)
that returns the product of all integers located in the right diagonal of the matrix.

The **right diagonal** of a square matrix consists of the elements that run from the **top-right corner**
to the **bottom-left corner**. In other words, for an n×n matrix, the right diagonal includes the elements
at positions (0, n−1), (1, n−2), (2, n−3), …, (n−1, 0).

You can assume:
- The matrix is square (same number of rows and columns).
- All integers are between 1 and 100.

Parameters:
    matrix: A 2D list of integers (square matrix)

Returns:
    The product of all integers along the right diagonal.

Example:

    matrix = [
        [2,  3,  4],
        [5,  6,  7],
        [8,  9, 10]
    ]

Right diagonal elements:
    [4, 6, 8]  (top-right, middle, bottom-left)

Computation:
    4 × 6 × 8 = 192

So the function returns 192.

Explanation:
    The right diagonal starts at the top-right element (matrix[0][2] = 4),
    then continues to matrix[1][1] = 6, and ends at the bottom-left element
    matrix[2][0] = 8.

[ESPAÑOL]

Producto de la Diagonal Derecha

Dada una lista 2D de enteros llamada matrix, escribe una función llamada product_of_right_diagonal(matrix)
que devuelva el producto de todos los enteros que se encuentran en la diagonal derecha de la matriz.

La **diagonal derecha** de una matriz cuadrada consiste en los elementos que van desde la esquina superior derecha
hasta la esquina inferior izquierda. En una matriz n×n, la diagonal derecha incluye los elementos en las posiciones
(0, n−1), (1, n−2), (2, n−3), …, (n−1, 0).

Puedes asumir:
- La matriz es cuadrada (mismo número de filas y columnas).
- Todos los enteros están entre 1 y 100.

Parámetros:
    matrix: Una lista 2D de enteros (matriz cuadrada)

Devuelve:
    El producto de todos los enteros en la diagonal derecha.

Ejemplo:

    matrix = [
        [2,  3,  4],
        [5,  6,  7],
        [8,  9, 10]
    ]

Elementos de la diagonal derecha:
    [4, 6, 8]

Cálculo:
    4 × 6 × 8 = 192

Por lo tanto, la función devuelve 192.
"""
def product_of_right_diagonal(matrix):
    return 0 # Dummy return


# Test Cases for product_of_right_diagonal(matrix)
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
"""
Average Grades from Two Exams

Given two dictionaries exam1 and exam2 mapping student first names to integer grades,
write a function called average_grades(exam1, exam2) that returns a merged dictionary
mapping each student to the average grade of the two exams.

If a student is missing from one of the dictionaries, their grade for that exam is
considered zero. The average should be a float.

Parameters:
    exam1, exam2: two dictionaries mapping student first names (strings) to integer grades

Returns:
    A dictionary mapping each student to the average grade of the two exams

Example:
    average_grades(
        exam1 = { 'Alice': 90, 'Bob': 80 },
        exam2 = { 'Alice': 70, 'Charlie': 60 })

Returns:
    { 'Alice': 80.0, 'Bob': 40.0, 'Charlie': 30.0 }

Explanation:
    - Alice has grades 90 and 70, average is (90+70)/2 = 80.0
    - Bob has grade 80 in exam1 but missed exam2 (considered 0), average is (80+0)/2 = 40.0
    - Charlie has grade 60 in exam2 but missed exam1 (considered 0), average is (0+60)/2 = 30.0

[ESPAÑOL]

Promedio de Calificaciones de Dos Exámenes

Dadas dos diccionarios exam1 y exam2 que asocian nombres de estudiantes a calificaciones
enteras, escribe una función llamada average_grades(exam1, exam2) que devuelva un diccionario
mezclado asociando cada estudiante al promedio de sus calificaciones en ambos exámenes.

Si un estudiante no aparece en uno de los diccionarios, su calificación para ese examen
se considera 0. El promedio debe ser un número flotante.

Parámetros:
    exam1, exam2: dos diccionarios que asocian nombres de estudiantes (cadenas) a calificaciones enteras

Devuelve:
    Un diccionario que asocia a cada estudiante con el promedio de sus dos calificaciones

Ejemplo:
    average_grades(
        exam1 = { 'Alice': 90, 'Bob': 80 },
        exam2 = { 'Alice': 70, 'Charlie': 60 })

Devuelve:
    { 'Alice': 80.0, 'Bob': 40.0, 'Charlie': 30.0 }

Explicación:
    - Alice tiene calificaciones 90 y 70, promedio (90+70)/2 = 80.0
    - Bob tiene calificación 80 en exam1 pero no apareció en exam2 (0), promedio (80+0)/2 = 40.0
    - Charlie tiene calificación 60 en exam2 pero no apareció en exam1 (0), promedio (0+60)/2 = 30.0
"""
def average_grades(exam1, exam2):
    return {} # Dummy return


# Test cases for average_grades(exam1, exam2)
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

"""
Average Grades from Two Exams

Given two dictionaries exam1 and exam2 mapping student first names to integer grades,
write a function called average_grades(exam1, exam2) that returns a merged dictionary
mapping each student to the average grade of the two exams.

If a student is missing from one of the dictionaries, their grade for that exam is
considered zero. The average should be a float.

Parameters:
    exam1, exam2: two dictionaries mapping student first names (strings) to integer grades

Returns:
    A dictionary mapping each student to the average grade of the two exams

Example:
    average_grades(
        exam1 = { 'Alice': 90, 'Bob': 80 },
        exam2 = { 'Alice': 70, 'Charlie': 60 })

Returns:
    { 'Alice': 80.0, 'Bob': 40.0, 'Charlie': 30.0 }

Explanation:
    - Alice has grades 90 and 70, average is (90+70)/2 = 80.0
    - Bob has grade 80 in exam1 but missed exam2 (considered 0), average is (80+0)/2 = 40.0
    - Charlie has grade 60 in exam2 but missed exam1 (considered 0), average is (0+60)/2 = 30.0

[ESPAÑOL]

Promedio de Calificaciones de Dos Exámenes

Dadas dos diccionarios exam1 y exam2 que asocian nombres de estudiantes a calificaciones
enteras, escribe una función llamada average_grades(exam1, exam2) que devuelva un diccionario
mezclado asociando cada estudiante al promedio de sus calificaciones en ambos exámenes.

Si un estudiante no aparece en uno de los diccionarios, su calificación para ese examen
se considera 0. El promedio debe ser un número flotante.

Parámetros:
    exam1, exam2: dos diccionarios que asocian nombres de estudiantes (cadenas) a calificaciones enteras

Devuelve:
    Un diccionario que asocia a cada estudiante con el promedio de sus dos calificaciones

Ejemplo:
    average_grades(
        exam1 = { 'Alice': 90, 'Bob': 80 },
        exam2 = { 'Alice': 70, 'Charlie': 60 })

Devuelve:
    { 'Alice': 80.0, 'Bob': 40.0, 'Charlie': 30.0 }

Explicación:
    - Alice tiene calificaciones 90 y 70, promedio (90+70)/2 = 80.0
    - Bob tiene calificación 80 en exam1 pero no apareció en exam2 (0), promedio (80+0)/2 = 40.0
    - Charlie tiene calificación 60 en exam2 pero no apareció en exam1 (0), promedio (0+60)/2 = 30.0
"""
def average_grades(exam1, exam2):
    return {} # Dummy return


# Test cases for average_grades(exam1, exam2)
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
"""
Most Frequent Starting Letter

Given a list of words, write a function most_frequent_start_letter(words) that returns
the letter that appears at the beginning of the most words in the list.
You can assume that every test case has exactly one correct answer.
Treat letters as case-insensitive (convert to lowercase).

Parameters:
    words: A list of strings (words)
Returns:
    The lowercase letter that begins the most words

Example:
    most_frequent_start_letter(words=["apple", "apricot", "banana", "avocado", "blueberry", "cherry"])
Returns:
    'a'
Explanation:
    Words starting with 'a': "apple", "apricot", "avocado" → 3 words
    Words starting with 'b': "banana", "blueberry" → 2 words
    Words starting with 'c': "cherry" → 1 word
    The most frequent starting letter is 'a'.

[ESPAÑOL]

Letra Inicial Más Frecuente

Dada una lista de palabras, escribe una función most_frequent_start_letter(words)
que devuelva la letra que inicia la mayor cantidad de palabras en la lista.
Asume que cada caso de prueba tiene exactamente una respuesta correcta.
Trata las letras sin distinguir mayúsculas de minúsculas (convierte a minúsculas).

Parámetros:
    words: Una lista de cadenas (palabras)
Devuelve:
    La letra en minúscula que inicia más palabras

Ejemplo:
    most_frequent_start_letter(words=["apple", "apricot", "banana", "avocado", "blueberry", "cherry"])
Devuelve:
    'a'
Explicación:
    Palabras que comienzan con 'a': "apple", "apricot", "avocado" → 3 palabras
    Palabras que comienzan con 'b': "banana", "blueberry" → 2 palabras
    Palabras que comienzan con 'c': "cherry" → 1 palabra
    La letra inicial más frecuente es 'a'.
"""
def most_frequent_start_letter(words):
    return "" # Dummy return


# Test Cases for most_frequent_start_letter(words)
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

"""
Most Frequent Starting Letter

Given a list of words, write a function most_frequent_start_letter(words) that returns
the letter that appears at the beginning of the most words in the list.
You can assume that every test case has exactly one correct answer.
Treat letters as case-insensitive (convert to lowercase).

Parameters:
    words: A list of strings (words)
Returns:
    The lowercase letter that begins the most words

Example:
    most_frequent_start_letter(words=["apple", "apricot", "banana", "avocado", "blueberry", "cherry"])
Returns:
    'a'
Explanation:
    Words starting with 'a': "apple", "apricot", "avocado" → 3 words
    Words starting with 'b': "banana", "blueberry" → 2 words
    Words starting with 'c': "cherry" → 1 word
    The most frequent starting letter is 'a'.

[ESPAÑOL]

Letra Inicial Más Frecuente

Dada una lista de palabras, escribe una función most_frequent_start_letter(words)
que devuelva la letra que inicia la mayor cantidad de palabras en la lista.
Asume que cada caso de prueba tiene exactamente una respuesta correcta.
Trata las letras sin distinguir mayúsculas de minúsculas (convierte a minúsculas).

Parámetros:
    words: Una lista de cadenas (palabras)
Devuelve:
    La letra en minúscula que inicia más palabras

Ejemplo:
    most_frequent_start_letter(words=["apple", "apricot", "banana", "avocado", "blueberry", "cherry"])
Devuelve:
    'a'
Explicación:
    Palabras que comienzan con 'a': "apple", "apricot", "avocado" → 3 palabras
    Palabras que comienzan con 'b': "banana", "blueberry" → 2 palabras
    Palabras que comienzan con 'c': "cherry" → 1 palabra
    La letra inicial más frecuente es 'a'.
"""
def most_frequent_start_letter(words):
    return "" # Dummy return


# Test Cases for most_frequent_start_letter(words)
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
"""
Unique Word Lengths

Given a set of words, write a function unique_word_lengths(words) that returns
the set of unique lengths of the words in the input set.

Parameters:
    words: A set of strings (words)
Returns:
    A set of integers representing the unique word lengths

Example:
    unique_word_lengths(words={"apple", "banana", "kiwi", "pear"})
Returns:
    {4, 5, 6}
Explanation:
    Word lengths:
        "apple" → 5
        "banana" → 6
        "kiwi" → 4
        "pear" → 4
    The unique lengths are {4, 5, 6}.

[ESPAÑOL]

Longitudes de Palabras Únicas

Dado un conjunto de palabras, escribe una función unique_word_lengths(words)
que devuelva el conjunto de longitudes únicas de las palabras en el conjunto de entrada.

Parámetros:
    words: Un conjunto de cadenas (palabras)
Devuelve:
    Un conjunto de enteros que representan las longitudes de palabra únicas

Ejemplo:
    unique_word_lengths(words={"apple", "banana", "kiwi", "pear"})
Devuelve:
    {4, 5, 6}
Explicación:
    Longitudes de palabras:
        "apple" → 5
        "banana" → 6
        "kiwi" → 4
        "pear" → 4
    Las longitudes únicas son {4, 5, 6}.
"""
def unique_word_lengths(words):
    return set() # Dummy return


# Test cases for unique_word_lengths(words)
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

"""
Unique Word Lengths

Given a set of words, write a function unique_word_lengths(words) that returns
the set of unique lengths of the words in the input set.

Parameters:
    words: A set of strings (words)
Returns:
    A set of integers representing the unique word lengths

Example:
    unique_word_lengths(words={"apple", "banana", "kiwi", "pear"})
Returns:
    {4, 5, 6}
Explanation:
    Word lengths:
        "apple" → 5
        "banana" → 6
        "kiwi" → 4
        "pear" → 4
    The unique lengths are {4, 5, 6}.

[ESPAÑOL]

Longitudes de Palabras Únicas

Dado un conjunto de palabras, escribe una función unique_word_lengths(words)
que devuelva el conjunto de longitudes únicas de las palabras en el conjunto de entrada.

Parámetros:
    words: Un conjunto de cadenas (palabras)
Devuelve:
    Un conjunto de enteros que representan las longitudes de palabra únicas

Ejemplo:
    unique_word_lengths(words={"apple", "banana", "kiwi", "pear"})
Devuelve:
    {4, 5, 6}
Explicación:
    Longitudes de palabras:
        "apple" → 5
        "banana" → 6
        "kiwi" → 4
        "pear" → 4
    Las longitudes únicas son {4, 5, 6}.
"""
def unique_word_lengths(words):
    return set() # Dummy return


# Test cases for unique_word_lengths(words)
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
"""
Count Unique Words of Length k

Given a list of sets of words, write a function count_unique_words_of_length(word_sets, k)
that returns the number of unique words of length k across all sets. Each set may contain
duplicates internally or overlap with other sets, but only unique words of length k should
be counted.

Parameters:
    word_sets: A list of sets of strings (words)
    k: An integer representing the desired word length

Returns:
    An integer count of unique words of length k across all sets

Example:
    count_unique_words_of_length(
        word_sets=[{"apple", "banana", "kiwi"}, {"pear", "plum", "kiwi"}],
        k=4
    )
Returns:
    2
Explanation:
    All words combined: {"apple", "banana", "kiwi", "pear", "plum"}
    Words of length 4: "kiwi", "pear", "plum" → 3 words
    Only unique words are counted: "kiwi", "pear", "plum" → 3 → returns 3

[ESPAÑOL]

Contar Palabras Únicas de Longitud k

Dada una lista de conjuntos de palabras, escribe una función count_unique_words_of_length(word_sets, k)
que devuelva el número de palabras únicas de longitud k en todos los conjuntos. Cada conjunto
puede contener duplicados internamente o solaparse con otros conjuntos, pero solo se cuentan
las palabras únicas de longitud k.

Parámetros:
    word_sets: Una lista de conjuntos de cadenas (palabras)
    k: Un entero que representa la longitud de palabra deseada

Devuelve:
    Un entero con la cantidad de palabras únicas de longitud k en todos los conjuntos

Ejemplo:
    count_unique_words_of_length(
        word_sets=[{"apple", "banana", "kiwi"}, {"pear", "plum", "kiwi"}],
        k=4
    )
Devuelve:
    3
Explicación:
    Todas las palabras combinadas: {"apple", "banana", "kiwi", "pear", "plum"}
    Palabras de longitud 4: "kiwi", "pear", "plum" → 3 palabras únicas
    Por lo tanto, devuelve 3.
"""
def count_unique_words_of_length(word_sets, k):
    return 0 # Dummy return


# Test cases for count_unique_words_of_length(word_sets, k)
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

"""
Count Unique Words of Length k

Given a list of sets of words, write a function count_unique_words_of_length(word_sets, k)
that returns the number of unique words of length k across all sets. Each set may contain
duplicates internally or overlap with other sets, but only unique words of length k should
be counted.

Parameters:
    word_sets: A list of sets of strings (words)
    k: An integer representing the desired word length

Returns:
    An integer count of unique words of length k across all sets

Example:
    count_unique_words_of_length(
        word_sets=[{"apple", "banana", "kiwi"}, {"pear", "plum", "kiwi"}],
        k=4
    )
Returns:
    2
Explanation:
    All words combined: {"apple", "banana", "kiwi", "pear", "plum"}
    Words of length 4: "kiwi", "pear", "plum" → 3 words
    Only unique words are counted: "kiwi", "pear", "plum" → 3 → returns 3

[ESPAÑOL]

Contar Palabras Únicas de Longitud k

Dada una lista de conjuntos de palabras, escribe una función count_unique_words_of_length(word_sets, k)
que devuelva el número de palabras únicas de longitud k en todos los conjuntos. Cada conjunto
puede contener duplicados internamente o solaparse con otros conjuntos, pero solo se cuentan
las palabras únicas de longitud k.

Parámetros:
    word_sets: Una lista de conjuntos de cadenas (palabras)
    k: Un entero que representa la longitud de palabra deseada

Devuelve:
    Un entero con la cantidad de palabras únicas de longitud k en todos los conjuntos

Ejemplo:
    count_unique_words_of_length(
        word_sets=[{"apple", "banana", "kiwi"}, {"pear", "plum", "kiwi"}],
        k=4
    )
Devuelve:
    3
Explicación:
    Todas las palabras combinadas: {"apple", "banana", "kiwi", "pear", "plum"}
    Palabras de longitud 4: "kiwi", "pear", "plum" → 3 palabras únicas
    Por lo tanto, devuelve 3.
"""
def count_unique_words_of_length(word_sets, k):
    return 0 # Dummy return


# Test cases for count_unique_words_of_length(word_sets, k)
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
"""
SUM OF EVEN NUMBERS RECURSIVELY

WARNING: FOR ANY CREDIT, THE FUNCTION MUST BE IMPLEMENTED USING RECURSION.
LOOPS OR BUILT-IN SUM FUNCTIONS WILL NOT BE ACCEPTED.

Define a recursive function `sum_even_to_n(n)` that takes a non-negative integer n
and returns the sum of all even integers from 1 to n. The function must use straightforward recursion.

Parameters:
    n: Non-negative integer

Returns:
    An integer representing the sum of all even numbers from 1 to n

Example:
    sum_even_to_n(6)
Returns:
    12
Explanation:
    Even numbers from 1 to 6: 2, 4, 6 → sum = 2 + 4 + 6 = 12

[ESPAÑOL]

SUMA DE NÚMEROS PARES RECURSIVAMENTE

ADVERTENCIA: PARA CUALQUIER CRÉDITO, LA FUNCIÓN DEBE IMPLEMENTARSE USANDO RECURSIÓN.
NO SE ACEPTAN BUCLES NI FUNCIONES BUILT-IN DE SUMA.

Define una función recursiva `sum_even_to_n(n)` que recibe un entero no negativo n
y devuelve la suma de todos los números pares de 1 a n. La función debe usar recursión directa.

Parámetros:
    n: Entero no negativo

Devuelve:
    Un entero representando la suma de todos los números pares de 1 a n

Ejemplo:
    sum_even_to_n(6)
Devuelve:
    12
Explicación:
    Números pares de 1 a 6: 2, 4, 6 → suma = 2 + 4 + 6 = 12
"""
def sum_even_to_n(n):
    return 0


# Test cases for sum_even_to_n(n)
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

"""
SUM OF EVEN NUMBERS RECURSIVELY

WARNING: FOR ANY CREDIT, THE FUNCTION MUST BE IMPLEMENTED USING RECURSION.
LOOPS OR BUILT-IN SUM FUNCTIONS WILL NOT BE ACCEPTED.

Define a recursive function `sum_even_to_n(n)` that takes a non-negative integer n
and returns the sum of all even integers from 1 to n. The function must use straightforward recursion.

Parameters:
    n: Non-negative integer

Returns:
    An integer representing the sum of all even numbers from 1 to n

Example:
    sum_even_to_n(6)
Returns:
    12
Explanation:
    Even numbers from 1 to 6: 2, 4, 6 → sum = 2 + 4 + 6 = 12

[ESPAÑOL]

SUMA DE NÚMEROS PARES RECURSIVAMENTE

ADVERTENCIA: PARA CUALQUIER CRÉDITO, LA FUNCIÓN DEBE IMPLEMENTARSE USANDO RECURSIÓN.
NO SE ACEPTAN BUCLES NI FUNCIONES BUILT-IN DE SUMA.

Define una función recursiva `sum_even_to_n(n)` que recibe un entero no negativo n
y devuelve la suma de todos los números pares de 1 a n. La función debe usar recursión directa.

Parámetros:
    n: Entero no negativo

Devuelve:
    Un entero representando la suma de todos los números pares de 1 a n

Ejemplo:
    sum_even_to_n(6)
Devuelve:
    12
Explicación:
    Números pares de 1 a 6: 2, 4, 6 → suma = 2 + 4 + 6 = 12
"""
def sum_even_to_n(n):
    return 0


# Test cases for sum_even_to_n(n)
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

"""
PRODUCT OF CORRESPONDING ELEMENTS RECURSIVELY

WARNING: FOR ANY CREDIT, THE FUNCTION MUST BE IMPLEMENTED USING RECURSION.
LOOPS OR BUILT-IN MAP/FUNCTIONS WILL NOT BE ACCEPTED.

Define a recursive function `product_lists_recursive(list1, list2)` that takes two lists
of integers of the same length and returns a list containing the product of corresponding
elements. The function must use straightforward recursion.

Parameters:
    list1: List of integers
    list2: List of integers (same length as list1)

Returns:
    A list of integers representing the element-wise product of list1 and list2

Example:
    product_lists_recursive([1, 2, 3], [4, 5, 6])
Returns:
    [4, 10, 18]
Explanation:
    1*4 = 4, 2*5 = 10, 3*6 = 18 → return [4, 10, 18]

[ESPAÑOL]

PRODUCTO DE ELEMENTOS CORRESPONDIENTES RECURSIVAMENTE

ADVERTENCIA: PARA CUALQUIER CRÉDITO, LA FUNCIÓN DEBE IMPLEMENTARSE USANDO RECURSIÓN.
NO SE ACEPTAN BUCLES NI FUNCIONES BUILT-IN COMO MAP.

Define una función recursiva `product_lists_recursive(list1, list2)` que recibe dos listas
de enteros de la misma longitud y devuelve una lista que contiene el producto de los elementos
correspondientes. La función debe usar recursión directa.

Parámetros:
    list1: Lista de enteros
    list2: Lista de enteros (misma longitud que list1)

Devuelve:
    Una lista de enteros representando el producto elemento a elemento de list1 y list2

Ejemplo:
    product_lists_recursive([1, 2, 3], [4, 5, 6])
Devuelve:
    [4, 10, 18]
Explicación:
    1*4 = 4, 2*5 = 10, 3*6 = 18 → devuelve [4, 10, 18]
"""
def product_lists_recursive(list1, list2):
    return []


# Test cases for product_lists_recursive(list1, list2)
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

"""
PRODUCT OF CORRESPONDING ELEMENTS RECURSIVELY

WARNING: FOR ANY CREDIT, THE FUNCTION MUST BE IMPLEMENTED USING RECURSION.
LOOPS OR BUILT-IN MAP/FUNCTIONS WILL NOT BE ACCEPTED.

Define a recursive function `product_lists_recursive(list1, list2)` that takes two lists
of integers of the same length and returns a list containing the product of corresponding
elements. The function must use straightforward recursion.

Parameters:
    list1: List of integers
    list2: List of integers (same length as list1)

Returns:
    A list of integers representing the element-wise product of list1 and list2

Example:
    product_lists_recursive([1, 2, 3], [4, 5, 6])
Returns:
    [4, 10, 18]
Explanation:
    1*4 = 4, 2*5 = 10, 3*6 = 18 → return [4, 10, 18]

[ESPAÑOL]

PRODUCTO DE ELEMENTOS CORRESPONDIENTES RECURSIVAMENTE

ADVERTENCIA: PARA CUALQUIER CRÉDITO, LA FUNCIÓN DEBE IMPLEMENTARSE USANDO RECURSIÓN.
NO SE ACEPTAN BUCLES NI FUNCIONES BUILT-IN COMO MAP.

Define una función recursiva `product_lists_recursive(list1, list2)` que recibe dos listas
de enteros de la misma longitud y devuelve una lista que contiene el producto de los elementos
correspondientes. La función debe usar recursión directa.

Parámetros:
    list1: Lista de enteros
    list2: Lista de enteros (misma longitud que list1)

Devuelve:
    Una lista de enteros representando el producto elemento a elemento de list1 y list2

Ejemplo:
    product_lists_recursive([1, 2, 3], [4, 5, 6])
Devuelve:
    [4, 10, 18]
Explicación:
    1*4 = 4, 2*5 = 10, 3*6 = 18 → devuelve [4, 10, 18]
"""
def product_lists_recursive(list1, list2):
    return []


# Test cases for product_lists_recursive(list1, list2)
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

"""
ROTATE SQUARE MATRIX 90 DEGREES CLOCKWISE

WARNING: FOR ANY CREDIT, THE FUNCTION MUST USE LIST COMPREHENSION OR NESTED LOOPS.
BUILT-IN MATRIX ROTATION FUNCTIONS OR NUMPY ARE NOT ALLOWED.

Define a function `rotate_matrix_90(matrix)` that takes a square matrix (2D list)
and returns a new matrix that is the original rotated 90 degrees clockwise.

Parameters:
    matrix: A square 2D list of integers (n x n)

Returns:
    A new 2D list representing the rotated matrix

Example:
    rotate_matrix_90([
        [1, 2],
        [3, 4]
    ])
Returns:
    [
        [3, 1],
        [4, 2]
    ]
Explanation:
    Rotating clockwise 90 degrees:
    Original:        Rotated:
    [1, 2]           [3, 1]
    [3, 4]           [4, 2]

[ESPAÑOL]

ROTAR MATRIZ CUADRADA 90 GRADOS EN SENTIDO HORARIO

ADVERTENCIA: PARA CUALQUIER CRÉDITO, LA FUNCIÓN DEBE USAR LIST COMPREHENSION O BUCLES ANIDADOS.
NO SE PERMITEN FUNCIONES BUILT-IN DE ROTACIÓN NI NUMPY.

Define una función `rotate_matrix_90(matrix)` que recibe una matriz cuadrada (lista 2D)
y devuelve una nueva matriz que es la original rotada 90 grados en sentido horario.

Parámetros:
    matrix: Lista 2D de enteros cuadrada (n x n)

Devuelve:
    Una nueva lista 2D que representa la matriz rotada

Ejemplo:
    rotate_matrix_90([
        [1, 2],
        [3, 4]
    ])
Devuelve:
    [
        [3, 1],
        [4, 2]
    ]
Explicación:
    Rotación 90 grados en sentido horario:
    Original:        Rotada:
    [1, 2]           [3, 1]
    [3, 4]           [4, 2]
"""
def rotate_matrix_90(matrix):
    return []


# Test cases for rotate_matrix_90(matrix)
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

"""
ROTATE SQUARE MATRIX 90 DEGREES CLOCKWISE

WARNING: FOR ANY CREDIT, THE FUNCTION MUST USE LIST COMPREHENSION OR NESTED LOOPS.
BUILT-IN MATRIX ROTATION FUNCTIONS OR NUMPY ARE NOT ALLOWED.

Define a function `rotate_matrix_90(matrix)` that takes a square matrix (2D list)
and returns a new matrix that is the original rotated 90 degrees clockwise.

Parameters:
    matrix: A square 2D list of integers (n x n)

Returns:
    A new 2D list representing the rotated matrix

Example:
    rotate_matrix_90([
        [1, 2],
        [3, 4]
    ])
Returns:
    [
        [3, 1],
        [4, 2]
    ]
Explanation:
    Rotating clockwise 90 degrees:
    Original:        Rotated:
    [1, 2]           [3, 1]
    [3, 4]           [4, 2]

[ESPAÑOL]

ROTAR MATRIZ CUADRADA 90 GRADOS EN SENTIDO HORARIO

ADVERTENCIA: PARA CUALQUIER CRÉDITO, LA FUNCIÓN DEBE USAR LIST COMPREHENSION O BUCLES ANIDADOS.
NO SE PERMITEN FUNCIONES BUILT-IN DE ROTACIÓN NI NUMPY.

Define una función `rotate_matrix_90(matrix)` que recibe una matriz cuadrada (lista 2D)
y devuelve una nueva matriz que es la original rotada 90 grados en sentido horario.

Parámetros:
    matrix: Lista 2D de enteros cuadrada (n x n)

Devuelve:
    Una nueva lista 2D que representa la matriz rotada

Ejemplo:
    rotate_matrix_90([
        [1, 2],
        [3, 4]
    ])
Devuelve:
    [
        [3, 1],
        [4, 2]
    ]
Explicación:
    Rotación 90 grados en sentido horario:
    Original:        Rotada:
    [1, 2]           [3, 1]
    [3, 4]           [4, 2]
"""
def rotate_matrix_90(matrix):
    return []


# Test cases for rotate_matrix_90(matrix)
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





