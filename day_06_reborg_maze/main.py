def right():
    turn_left()
    turn_left()
    turn_left()
while at_goal() != True :
        if right_is_clear():
            right()
            move()
        elif wall_on_right and front_is_clear():
            move()
        else:
            turn_left()
