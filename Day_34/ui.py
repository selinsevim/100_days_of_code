THEME_COLOR = "#375362"
from tkinter import *
from quiz_brain import QuizBrain
from data import question_data


class QuizInterface:
    def __init__(self):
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
            (150, 125), text="Text comes here", font=("Arial", 20, "italic")
        )
        self.score = 0
        self.score_label = Label(self.window, text=f"Score: {self.score}", fg="white")
        self.score_config()
        self.canvas_config()
        self.window.mainloop()

    def button_config(self):
        self.false_button = Button(
            self.window, image=self.false_button_image, highlightthickness=0, bd=0
        )
        self.false_button.grid(row=2, column=0)

        self.true_button = Button(
            self.window,
            image=self.true_button_image,
            highlightthickness=0,
            bd=0,
            command=self.get_next_question,
        )
        self.true_button.grid(row=2, column=1)

    def canvas_config(self):
        self.canvas.itemconfigure(self.quiz_text, text="new text")
        self.canvas.grid(row=1, column=0, columnspan=2, padx=20, pady=20)

    def score_config(self):
        self.score_label.configure(
            text=f"Score: {self.score}",
            font=("Courier", 12),
            bg=self.color,
        )
        self.score_label.grid(row=0, column=1)

    def get_next_question(self):
        quiz = QuizBrain(question_data)
        self.canvas.itemconfigure(self.quiz_text, text=quiz.next_question())


QuizInterface()


# window = Tk()
# false_button_image = PhotoImage(
#     file="/Users/selinsevim/Documents/100_days_of_code/Day_34/images/false.png"
# )
# true_button_image = PhotoImage(
#     file="/Users/selinsevim/Documents/100_days_of_code/Day_34/images/true.png"
# )
# canvas = Canvas(width=300, height=250)
# canvas.create_text((150, 125), text="Text comes here", font=("Arial", 20, "italic"))
# canvas.grid(row=1, column=0, columnspan=2)

# false_button = Button(window, image=false_button_image, highlightthickness=0, bd=0)
# false_button.grid(row=2, column=0)

# true_button = Button(window, image=true_button_image, highlightthickness=0, bd=0)
# true_button.grid(row=2, column=1)
# window.mainloop()
