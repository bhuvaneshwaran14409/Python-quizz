# MEMBER 2: Quiz logic
# Concepts: functions, random, slicing, conditions.

import random
from questions import QUESTIONS


def get_questions(topic, count=5):
    """Pick `count` random questions from a topic."""
    pool = QUESTIONS[topic][:]      # copy, so the original list is not changed
    random.shuffle(pool)            # mix the order
    return pool[:count]             # slicing: first `count` items


def check_answer(question, choice):
    """Return True if the chosen option is the right one."""
    return choice == question["answer"]


def get_grade(score, total):
    """Convert the score into a percentage and a grade."""
    percent = score / total * 100
    if percent >= 90:
        grade = "A"
    elif percent >= 75:
        grade = "B"
    elif percent >= 50:
        grade = "C"
    else:
        grade = "Try again"
    return percent, grade
  
