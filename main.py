from question_model import Question
from data import question_data
from quiz_brain import QuizBrain
from ui import QuizInterface
from tkinter import *
# import requests
# import time

# api_response = requests.get(url="https://opentdb.com/api.php?amount=20&category=9&difficulty=easy&type=boolean")
# api_response.raise_for_status()
# api_data = api_response.json()


question_bank = []
for question in question_data:
    question_text = question["question"]
    question_answer = question["correct_answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)


quiz = QuizBrain(question_bank)


quizinterface = QuizInterface(quiz)


# def wrong_answer():
#     canvas.config(background="red")


# def right_answer():
#     canvas.config(background="green")
   

# window = Tk()
# window.title("API Quiz")
# window.config(padx=50, pady=50, background=THEME_COLOR)

# canvas = Canvas(width=300, height=414, bg="white")
# question_text = canvas.create_text(150,207, text="Question comes here", width=250, font=("Helvetica", 20, "bold"), fill="black")

# canvas.grid(row=0, column=0, columnspan=2, pady=30)



# while quiz.still_has_questions():
#     quiz.next_question()




# window.mainloop()
