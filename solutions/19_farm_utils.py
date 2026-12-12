def harvest_if_ready():
    if can_harvest():
        harvest()

def water_if_dry():
    if get_water() < 0.5:
        use_item(Items.Water)
