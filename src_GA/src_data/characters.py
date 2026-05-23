import random

class Gladiator:
    def __init__(self, name, hp, armor, stamina):
        self.name = name
        self.max_hp = hp
        self.hp = hp 
        self.max_armor = armor
        self.armor = armor
        self.stamina = stamina
        self.max_stamina = stamina 

    def is_alive(self):
        return self.hp > 0

    def restore_resources(self, armor_amount, stamina_amount):
        self.armor = min(self.max_armor, self.armor + armor_amount)    
        self.stamina = min(self.max_stamina, self.stamina + stamina_amount)

    #  FIXED: Shifted left to 4 spaces so it's a first-class method
    def take_damage(self, incoming_dmg):
        if self.armor > 0:
            self.armor -= incoming_dmg
            print(f" {self.name}'s armor absorbed the blow! (Took {incoming_dmg} damage)")
            if self.armor < 0:
                self.hp += self.armor # Subtracts negative remainder from health.
                self.armor = 0
                print(f" {self.name}'s armor was completely shattered!")
        else:
            self.hp -= incoming_dmg
            print(f" Direct hit! {self.name} took {incoming_dmg} damage straight to health!")