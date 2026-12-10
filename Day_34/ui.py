THEME_COLOR = "#375362"
from tkinter import *
from quiz_brain import QuizBrain
from data import question_data


class QuizInterface:
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.color = THEME_COLOR
        self.window = Tk()
        self.window.title("Quiz Pop")
        self.window.configure(padx=20, pady=20, bg=self.color)
        self.false_button_image = PhotoImage(
            file="/Users/selinsevim/Documents/100_days_of_code/Day_34/images/false.png"
        )
        self.true_button_image = PhotoImage(
            file="/Users/selinsevim/Documents/100_days_of_code/Day_34/images/true.png"
        )
        self.button_config()
        self.canvas = Canvas(self.window, width=300, height=250)
        self.quiz_text = self.canvas.create_text(
            (150, 125), width=280, text="Text comes here", font=("Arial", 10, "italic")
        )
        self.score = 0
        self.score_label = Label(self.window, text=f"Score: {self.score}", fg="white")
        self.score_config()
        self.canvas_config()
        self.get_next_question()
        self.window.mainloop()

    def button_config(self):
        self.false_button = Button(
            self.window,
            image=self.false_button_image,
            highlightthickness=0,
            bd=0,
            command=self.true_pressed,
        )
        self.false_button.grid(row=2, column=0)

        self.true_button = Button(
            self.window,
            image=self.true_button_image,
            highlightthickness=0,
            bd=0,
            command=self.false_pressed,
        )
        self.true_button.grid(row=2, column=1)

    def canvas_config(self):
        self.canvas.itemconfigure(self.quiz_text, text="new text")
        self.canvas.grid(row=1, column=0, columnspan=2, padx=20, pady=20)

    def score_config(self):
        self.score_label.config(
            text=f"Score: {self.score}",
            font=("Courier", 12),
            bg=self.color,
        )
        self.score_label.grid(row=0, column=1)

    def get_next_question(self):
        self.score_config()
        self.canvas.config(bg="white")
        q_text = self.quiz.next_question()
        self.canvas.itemconfig(self.quiz_text, text=q_text)

    def true_pressed(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)

    def false_pressed(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)

    def give_feedback(self, is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")

        self.window.after(1000, self.get_next_question)
