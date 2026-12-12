def clear_and_move(direction):
    if not move(direction):
        if can_harvest():
            harvest()
        move(direction)

def move_toward_apple():
    apple = measure()
    if apple == None:
        return
    ax, ay = apple
    if get_pos_x() < ax:
        clear_and_move(East)
    elif get_pos_x() > ax:
        clear_and_move(West)
    elif get_pos_y() < ay:
        clear_and_move(North)
    elif get_pos_y() > ay:
        clear_and_move(South)

change_hat(Hats.Dinosaur_Hat)
while True:
    move_toward_apple()
