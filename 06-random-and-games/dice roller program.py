import random


# print("\u25cf \u250c \u2500 \u2510 \u2502 \u2514 \u2518")
# output - ● ┌ ─ ┐ │ └ ┘


# Fixed: Added commas between EVERY line in the dictionary tuples
dice_art = {
    1: (
        "┌────────┐",
        "│        │",
        "│    ●   │",
        "│        │",
        "└────────┘"
    ),
    2: (
        "┌────────┐",
        "│ ●      │",
        "│        │",
        "│      ● │",
        "└────────┘"
    ),
    3: (
        "┌────────┐",
        "│ ●      │",
        "│   ●    │",
        "│      ● │",
        "└────────┘"
    ),
    4: (
        "┌────────┐",
        "│ ●    ● │",
        "│        │",
        "│ ●    ● │",
        "└────────┘"
    ),
    5: (
        "┌────────┐",
        "│ ●    ● │",
        "│   ●    │",
        "│ ●    ● │",
        "└────────┘"
    ),
    6: (
        "┌────────┐",
        "│ ●    ● │",
        "│ ●    ● │",
        "│ ●    ● │",
        "└────────┘"
    ),
}  

dice = []
total = 0
num_of_dice = int(input("How many dice?: "))

for die in range(num_of_dice):
    dice.append(random.randint(1, 6))

# Prints the rolled dice values vertically
# for die in dice:
#     for line in dice_art.get(die):
#         print(line)


# How many dice?: 3
# ┌────────┐
# │ ●      │
# │        │
# │      ● │
# └────────┘
# ┌────────┐
# │ ●      │
# │        │
# │      ● │
# └────────┘
# ┌────────┐
# │ ●      │
# │        │
# │      ● │
# └────────┘
# Total: 6



# Prints the rolled dice values horizontal
# for line in range(5):
#     for die in dice:
#         print(dice_art.get(die)[line],end=" ")
#     print()
# How many dice?: 3
# ┌────────┐ ┌────────┐ ┌────────┐ 
# │ ●    ● │ │ ●    ● │ │ ●      │ 
# │        │ │        │ │        │ 
# │ ●    ● │ │ ●    ● │ │      ● │ 
# └────────┘ └────────┘ └────────┘ 
# Total: 10

for die in dice:
    total += die
    
print(f"Total: {total}")
