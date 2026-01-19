import random
import time
import csv
import math
import matplotlib.pyplot as plt

OUTPUT = 'vysledky.csv'


def random_data(n):
    items = []
    
    for _ in range(n):
        w = random.randint(1, 50)
        v = random.randint(1, 100)
        items.append((w, v))

    capacity = n * 25

    return items, capacity


def brute_force(items, capacity, n):
    if n == 0 or capacity == 0:
        return 0
    
    wt, val = items[n-1]
    
    #REKURZE
    if wt > capacity:
        return brute_force(items, capacity, n-1)
    else:
        return max(val + brute_force(items, capacity-wt, n-1),
                   brute_force(items, capacity, n-1))


def heuristic(items, capacity):
    sorted_items = sorted(items, key=lambda x: x[1]/x[0], reverse=True)
    total_value = 0
    current_weight = 0

    for wt, val in sorted_items:
        if current_weight + wt <= capacity:
            current_weight += wt
            total_value += val
            
    return total_value


def main():
    with open(OUTPUT, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["N", "Cas_BF", "Cas_Heur", "Hodnota_BF", "Hodnota_Heur", "Odhad_N_1hod"])

    plt.ion()
    fig, ax = plt.subplots()
    x_data = []
    y_bf = []
    y_heur = []
    n = 10

    print(f"{'N':<5} | {'BF(s)':<10} | {'Heur(s)':<10} | {'Est. 1h limit (N)'}")
    print("-" * 55)

    while True:
        items, capacity = random_data(n)

        # heuristika
        start = time.perf_counter()
        val_h = heuristic(items, capacity)
        time_h = time.perf_counter() - start

        # bruteforce
        start = time.perf_counter()
        val_bf = brute_force(items, capacity, n)
        time_bf = time.perf_counter() - start

        # approx odhad
        #est_limit = "N/A"
        #if time_bf > 0.001:
        guess = math.log2(3600 / time_bf)
        est_limit = f"{n + guess:.1f}"

        print(f"{n:<5} | {time_bf:.4f}     | {time_h:.6f}   | {est_limit}")

        with open(OUTPUT, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([n, time_bf, time_h, val_bf, val_h, est_limit])

        # Graf
        x_data.append(n)
        y_bf.append(time_bf)
        y_heur.append(time_h)

        ax.clear()
        ax.plot(x_data, y_bf, label='Brute Force', color='red', marker='o')
        ax.plot(x_data, y_heur, label='Heuristika', color='green', marker='x')
        ax.set_xlabel('Array size')
        ax.set_ylabel('Sekundy')
        ax.legend()
        ax.grid(True)
        plt.draw()
        plt.pause(0.1)

        n += 1

    plt.ioff()
    plt.show()

if __name__ == "__main__":
    main()