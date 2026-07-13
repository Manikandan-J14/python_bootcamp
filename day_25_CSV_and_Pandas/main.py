import pandas
import turtle

screen = turtle.Screen()
screen.title("U.S.States Game")
image = "blank_states_img.gif"
# add image as a new shape
screen.addshape(image)
# putting the added shape
turtle.shape(image)

data = pandas.read_csv("50_states.csv")
states = data["state"].to_list()
score = 0
correct_guess =[]

while len(correct_guess) < 50:
    answer_state =screen.textinput(title=f"({score}/50) states correct." ,prompt= "What's another state's name?").title()
    if answer_state == "Exit":
        break
    if answer_state in states:
        correct_guess.append(answer_state)
        score += 1
        co_ord = data[data.state == answer_state]
        # Create a turtle object
        pen = turtle.Turtle()
        pen.hideturtle()  # Hide the turtle cursor
        pen.penup()  # Lift the pen to avoid drawing lines
        # Move to the desired coordinates
        pen.goto(co_ord.x.item(),co_ord.y.item())  # Example coordinates (x=100, y=50)
        # Write text on the screen
        pen.write(answer_state)
# missed states....
states_to_learn = [state for state in states if state not in correct_guess]
data = pandas.DataFrame(states_to_learn)
data.to_csv("states_to_learn.csv")





