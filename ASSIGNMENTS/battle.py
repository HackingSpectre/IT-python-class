import random

hero_health = 50
monster_health = 50

print("Text-Based RPG Battle ")
print("Your hero and the monster both start with 50 health points.\n")

round_num = 1

while hero_health > 0 and monster_health > 0:
    print(f"--- Round {round_num} ---")

    hero_attack = random.randint(5, 15)
    monster_health -= hero_attack
    print(f"You strike the monster for {hero_attack} damage!")
    if monster_health <= 0:
        break


    monster_attack = random.randint(5, 15)
    hero_health -= monster_attack
    print(f"The monster hits you for {monster_attack} damage!")

    print(f"Your health: {max(hero_health,0)} | Monster health: {max(monster_health,0)}\n")

    round_num += 1
    input("Press Enter for the next round...")


print("\n=== Battle Over ===")
if hero_health > 0:
    print("You defeated the monster!")
else:
    print("The monster has slain you!")
