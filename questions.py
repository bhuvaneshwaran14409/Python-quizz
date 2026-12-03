# MEMBER 1: Question bank
# Concept: dictionary of lists, where each list holds dictionaries.
# To add a question, copy one block and edit it.

QUESTIONS = {
    "Basics": [
        {"question": "What is the output of print(type(5.0))?",
         "options": ["<class 'int'>", "<class 'float'>", "<class 'str'>", "<class 'double'>"],
         "answer": "<class 'float'>",
         "explanation": "Numbers with a decimal point are floats."},
        {"question": "Which symbol is used for comments in Python?",
         "options": ["//", "#", "/* */", "--"],
         "answer": "#",
         "explanation": "Everything after # on a line is ignored by Python."},
        {"question": "What is 7 // 2?",
         "options": ["3.5", "3", "4", "2"],
         "answer": "3",
         "explanation": "// is floor division. It drops the decimal part."},
        {"question": "Which is a valid variable name?",
         "options": ["2name", "my-name", "my_name", "my name"],
         "answer": "my_name",
         "explanation": "Names cannot start with a digit or contain spaces or hyphens."},
        {"question": "What does len('python') return?",
         "options": ["5", "6", "7", "Error"],
         "answer": "6",
         "explanation": "len() counts the characters. 'python' has 6."},
    ],
    "Loops": [
        {"question": "How many times does range(3) repeat a loop?",
         "options": ["2", "3", "4", "Infinite"],
         "answer": "3",
         "explanation": "range(3) gives 0, 1, 2, which is 3 values."},
        {"question": "Which keyword stops a loop immediately?",
         "options": ["stop", "exit", "break", "continue"],
         "answer": "break",
         "explanation": "break exits the loop. continue only skips to the next round."},
        {"question": "What is the last number printed by: for i in range(1, 5): print(i)?",
         "options": ["4", "5", "1", "0"],
         "answer": "4",
         "explanation": "range(1, 5) stops before 5."},
        {"question": "Which loop is best when you do not know how many repeats you need?",
         "options": ["for", "while", "if", "break"],
         "answer": "while",
         "explanation": "A while loop repeats as long as its condition is true."
         }
]
}
