TARGET = 100

def goto(x, y):
    while get_pos_x() < x:
        move(East)
    while get_pos_x() > x:
        move(West)
    while get_pos_y() < y:
        move(North)
    while get_pos_y() > y:
        move(South)

def boss():
    # Stays at (0,0) and owns the harvest decision.
    while True:
        if measure() != None and measure() >= TARGET:
            harvest()
        if get_entity_type() == None or get_entity_type() == Entities.Dead_Pumpkin:
            plant(Entities.Pumpkin)

def worker():
    # Replants dead tiles; never harvests the fusion tile.
    size = get_world_size()
    while True:
        for x in range(size):
            for y in range(size):
                if get_ground_type() == Grounds.Grassland:
                    till()
                if get_entity_type() == Entities.Dead_Pumpkin:
                    plant(Entities.Pumpkin)
                move(North)
            move(East)

def deploy():
    goto(0, 0)
    handle = spawn_drone(worker)
    if handle == None:
        quick_print("No drone slot for a worker; running solo.")
    boss()

deploy()
