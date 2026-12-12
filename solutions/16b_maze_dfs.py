DIRECTIONS = [North, East, South, West]

def opposite(d):
    if d == North:
        return South
    if d == South:
        return North
    if d == East:
        return West
    return East

def make_maze():
    plant(Entities.Bush)
    amount = get_world_size() * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
    use_item(Items.Weird_Substance, amount)

def solve_maze_dfs():
    # Each frame: [x, y, directions_still_to_try, direction_used_to_enter]
    start_dirs = [North, East, South, West]
    stack = [[get_pos_x(), get_pos_y(), start_dirs, None]]

    while stack != []:
        frame = stack[len(stack) - 1]

        if get_entity_type() == Entities.Treasure:
            harvest()
            return True

        if frame[2] == []:
            # Dead end: backtrack to the parent cell.
            entered_from = frame[3]
            stack.pop()
            if stack != []:
                move(opposite(entered_from))
            continue

        direction = frame[2].pop()
        if can_move(direction):
            move(direction)
            # Do not immediately walk back into the parent.
            child_dirs = []
            for d in DIRECTIONS:
                if d != opposite(direction):
                    child_dirs.append(d)
            stack.append([get_pos_x(), get_pos_y(), child_dirs, direction])

    return False

while True:
    make_maze()
    solve_maze_dfs()
