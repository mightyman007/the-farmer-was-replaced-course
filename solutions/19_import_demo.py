import farm_utils

while True:
    farm_utils.harvest_if_ready()
    farm_utils.water_if_dry()
    move(North)
