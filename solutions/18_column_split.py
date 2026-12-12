def worker(cols):
    size = get_world_size()
    start_x = get_pos_x()

    while True:
        x = 0
        while x < cols:
            for y in range(size):
                if can_harvest():
                    harvest()
                move(North)
            if x < cols - 1:
                move(East)
            x += 1
        while get_pos_x() != start_x:
            move(West)

def deploy():
    size = get_world_size()
    cols = 4
    x = 0

    # Spawn workers until the drone cap is reached.
    while x < size and num_drones() < max_drones():
        while get_pos_x() < x:
            move(East)
        spawn_drone(worker, cols)
        x += cols

    # The parent joins the work on the first stripe.
    while get_pos_x() != 0:
        move(West)
    worker(cols)

deploy()
