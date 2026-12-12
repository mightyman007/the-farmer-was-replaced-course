start = get_time()

for i in range(100):
    harvest()

elapsed = get_time() - start
quick_print("100 harvests took", elapsed, "seconds")
