import random
import time

def execute_player_turn(player, enemy):
    print(f"\n--- YOUR TURN ---")
    print("[1] Quick Stab   | Cost: 10 Stamina | Damage: 12-18")
    print("[2] Heavy Cleave | Cost: 25 Stamina | Damage: 25-40 (70% Accuracy)")
    print("[3] Catch Breath | Cost: 0 Stamina  | Restore Armor and Stamina")

    choice = input("Select action (1-3): ").strip()
    damage_dealt = 0

    if choice == '1':
        if player.stamina >= 10: 
            player.stamina -= 10
            damage_dealt = random.randint(12, 18)
            print(f"You lunged forward! Dealt {damage_dealt} damage.")
        else:
            print("Not enough stamina! You fumbled your footing.")

    elif choice == '2':
        if player.stamina >= 25:
            player.stamina -= 25
            # 30% chance to miss
            if random.random() < 0.30:
                print("Your heavy swing missed completely! The enemy dodged out of the way.")
            else:
                damage_dealt = random.randint(25, 40)
                print(f" CRITICAL IMPACT! You smashed the enemy with a powerful blow, dealing {damage_dealt} damage!")
        else:
            print("Not enough stamina for a heavy swing!")

    elif choice == '3':
        player.restore_resources(armor_amount=15, stamina_amount=25)
        print(" You took a defensive stance. Restored shield and stamina.")

    else:
        print("Hesitation cost you your turn!")

    # FIXED: Shifted out of the 'else' block so it processes damage on ALL options
    if damage_dealt > 0:
        enemy.take_damage(damage_dealt)


def execute_enemy_ai_turn(enemy, player):
    print(f"\n--- {enemy.name}'S TURN ---")
    time.sleep(1)

    ai_choice = random.choice(["light", "light", "heavy", "defend"])
    damage_dealt = 0

    if ai_choice == "heavy":
        if random.random() < 0.40:
            print(f" {enemy.name} swung a heavy mace but missed wide!")
        else:
            damage_dealt = random.randint(22, 32)
            print(f" OUCH! {enemy.name} landed a heavy blow for {damage_dealt} damage.")
            
    elif ai_choice == "light":
        damage_dealt = random.randint(10, 15)
        print(f" {enemy.name} slipped past your guard for {damage_dealt} damage.")

    else:
        enemy.restore_resources(armor_amount=10, stamina_amount=0)
        print(f" {enemy.name} raised their guard and reinforced their armor.") 

    if damage_dealt > 0:
        player.take_damage(damage_dealt)