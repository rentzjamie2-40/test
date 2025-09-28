import random

def roll_dice(sides=6):
    return random.randint(1, sides)

def roll_multiple_dice(num_dice=2, sides=6):
    rolls = [roll_dice(sides) for _ in range(num_dice)]
    return rolls, sum(rolls)

def simulate_dice_game(num_rolls=1000, target=7):
    successes = 0
    for _ in range(num_rolls):
        rolls, total = roll_multiple_dice(2, 6)
        if total == target:
            successes += 1
    probability = successes / num_rolls
    return successes, probability

def dice_statistics(num_rolls=100):
    results = {}
    for _ in range(num_rolls):
        roll = roll_dice()
        results[roll] = results.get(roll, 0) + 1
    return results

if __name__ == "__main__":
    print(f"Single dice roll (d6): {roll_dice()}")
    print(f"Single dice roll (d20): {roll_dice(20)}")

    rolls, total = roll_multiple_dice(3, 6)
    print(f"\nRolling 3d6: {rolls} = {total}")

    successes, prob = simulate_dice_game(10000, 7)
    print(f"\nProbability of rolling 7 with 2d6: {prob:.2%} ({successes}/10000)")

    stats = dice_statistics(600)
    print(f"\nDistribution of 600 d6 rolls:")
    for face in sorted(stats.keys()):
        print(f"  {face}: {stats[face]} times ({stats[face]/600:.1%})")