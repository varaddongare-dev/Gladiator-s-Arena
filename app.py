import os
import random
from flask import Flask, render_template, request, redirect, url_for, session
from characters import Gladiator
from dotenv import load_dotenv

# Load secret keys securely from a hidden config file if present
load_dotenv()

# Standard initialization automatically scans for your 'templates' folder
app = Flask(__name__)

# Uses your FLASK_SECRET_KEY from the .env file, with a local development backup
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev_fallback_arena_key_123")

@app.route("/", methods=["GET", "POST"])
def index():
    """Handles character registration and resets the match tracking state."""
    if request.method == "POST":
        user_name = request.form.get("player_name", "").strip() or "Unknown Warrior"
        
        enemy_pool = ["The Executioner", "Sir Ironside", "The Bloodhound", "Shadow Weaver", "The Berserker"]
        random_enemy_name = random.choice(enemy_pool)

        # Initialize the fresh browser session data mapping structures
        session["player"] = {"name": user_name, "max_hp": 100, "hp": 100, "max_armor": 40, "armor": 40, "stamina": 50, "max_stamina": 50}
        session["enemy"] = {"name": random_enemy_name, "max_hp": 85, "hp": 85, "max_armor": 20, "armor": 20}
        session["game_log"] = [f"Welcome, {user_name}! You have been thrown into the pits...", f"Your opponent tonight is: {random_enemy_name}!"]
        session["game_over"] = False
        
        return redirect(url_for("game"))

    # Render Gladiators_Arena.html in setup mode by not passing player statistics yet
    return render_template("Gladiators_Arena.html", player=None, enemy=None, logs=None, game_over=False)


@app.route("/game", methods=["GET", "POST"])
def game():
    """Processes turning calculations and serves the interactive active combat screen."""
    if "player" not in session:
        return redirect(url_for("index"))

    # Reconstruct Object instances from persistent cookie states
    p = session["player"]
    e = session["enemy"]
    
    player = Gladiator(p["name"], p["max_hp"], p["max_armor"], p["max_stamina"])
    player.hp, player.armor, player.stamina = p["hp"], p["armor"], p["stamina"]

    enemy = Gladiator(e["name"], e["max_hp"], e["max_armor"], 30)
    enemy.hp, enemy.armor = e["hp"], e["armor"]

    # Redirect immediately if the game was already marked over on a page reload
    if session.get("game_over"):
        if enemy.hp <= 0:
            return redirect(url_for("victory"))
        return render_template("Gladiators_Arena.html", player=p, enemy=e, logs=session["game_log"], game_over=True)

    # Process action requests arriving from web client interactive layout buttons
    if request.method == "POST":
        choice = request.form.get("action")
        player_damage = 0
        turn_logs = []
        action_successful = False  # Safety guard flag tracking to manage low-stamina turn pacing

        # Clear the welcome text if it exists in the log list to keep the feed fresh
        if session["game_log"] and ("Welcome" in session["game_log"][0] or "Welcome" in session["game_log"][-1]):
            session["game_log"] = []

        # --- PLAYER'S TURN LOGIC ---
        if choice == "1":
            if player.stamina >= 10:
                player.stamina -= 10
                player_damage = random.randint(12, 18)
                turn_logs.append(f"You lunged forward! Dealt {player_damage} damage.")
                action_successful = True
            else:
                turn_logs.append("Not enough stamina! You fumbled your footing.")
                
        elif choice == "2":
            if player.stamina >= 25:
                player.stamina -= 25
                if random.random() < 0.30:
                    turn_logs.append("Your heavy swing missed completely! The enemy dodged.")
                else:
                    player_damage = random.randint(25, 40)
                    turn_logs.append(f"CRITICAL IMPACT! You smashed the enemy dealing {player_damage} damage!")
                action_successful = True
            else:
                turn_logs.append("Not enough stamina for a heavy swing!")
                
        elif choice == "3":
            player.restore_resources(armor_amount=15, stamina_amount=25)
            turn_logs.append("You took a defensive stance. Restored shield and stamina.")
            action_successful = True

        # Resolve Player Damage Calculations
        if player_damage > 0:
            if enemy.armor > 0:
                enemy.armor -= player_damage
                turn_logs.append(f"Enemy armor absorbed the blow! (Took {player_damage} damage)")
                if enemy.armor < 0:
                    enemy.hp += enemy.armor
                    enemy.armor = 0
                    turn_logs.append("Enemy armor was completely shattered!")
            else:
                enemy.hp -= player_damage
                turn_logs.append(f"Direct hit! {enemy.name} took {player_damage} damage straight to health!")

        # Evaluate Enemy Down-State (Player Wins!)
        if not enemy.is_alive():
            session["game_over"] = True
            turn_logs.append(f"VICTORY! {player.name} has conquered the arena floor.")
            
            # Commit updates to session before moving paths
            session["game_log"] = turn_logs + session["game_log"]
            session["enemy"] = {"name": enemy.name, "max_hp": enemy.max_hp, "hp": 0, "max_armor": enemy.max_armor, "armor": 0}
            session["player"] = {"name": player.name, "max_hp": player.max_hp, "hp": max(0, player.hp), "max_armor": player.max_armor, "armor": player.armor, "stamina": player.stamina, "max_stamina": player.max_stamina}
            return redirect(url_for("victory"))
        
        # Enemy Response Processing AI Segment (Only runs if player's turn was valid)
        if enemy.is_alive() and action_successful:
            ai_choice = random.choice(["light", "light", "heavy", "defend"])
            enemy_damage = 0

            if ai_choice == "heavy":
                if random.random() < 0.40:
                    turn_logs.append(f"The enemy swung a heavy mace but missed wide!")
                else:
                    enemy_damage = random.randint(22, 32)
                    turn_logs.append(f"The enemy landed a heavy blow for {enemy_damage} damage.")
            elif ai_choice == "light":
                enemy_damage = random.randint(10, 15)
                turn_logs.append(f"The enemy slipped past your guard for {enemy_damage} damage.")
            else:
                enemy.armor = min(enemy.max_armor, enemy.armor + 10)
                turn_logs.append("The enemy raised their guard and reinforced their armor.")

            if enemy_damage > 0:
                if player.armor > 0:
                    player.armor -= enemy_damage
                    turn_logs.append(f"Your armor absorbed the blow! (Took {enemy_damage} damage)")
                    if player.armor < 0:
                        player.hp += player.armor
                        player.armor = 0
                        turn_logs.append("Your armor was completely shattered!")
                else:
                    player.hp -= enemy_damage
                    turn_logs.append(f"Direct hit! You took {enemy_damage} damage straight to health!")

            # Evaluate Player Down-State (Defeat Layout)
            if not player.is_alive():
                session["game_over"] = True
                turn_logs.append(f"DEFEAT... {player.name}'s run ends here.")
                
                session["game_log"] = turn_logs + session["game_log"]
                session["player"] = {"name": player.name, "max_hp": player.max_hp, "hp": 0, "max_armor": player.max_armor, "armor": 0, "stamina": player.stamina, "max_stamina": player.max_stamina}
                session["enemy"] = {"name": enemy.name, "max_hp": enemy.max_hp, "hp": max(0, enemy.hp), "max_armor": enemy.max_armor, "armor": enemy.armor}
                
                return render_template("Gladiators_Arena.html", player=session["player"], enemy=session["enemy"], logs=session["game_log"], game_over=True)

        # Update Session tracking structures sequentially if fight continues or player fumbled
        session["game_log"] = turn_logs + session["game_log"]
        session["player"] = {"name": player.name, "max_hp": player.max_hp, "hp": max(0, player.hp), "max_armor": player.max_armor, "armor": player.armor, "stamina": player.stamina, "max_stamina": player.max_stamina}
        session["enemy"] = {"name": enemy.name, "max_hp": enemy.max_hp, "hp": max(0, enemy.hp), "max_armor": enemy.max_armor, "armor": enemy.armor}

    return render_template("Gladiators_Arena.html", player=session["player"], enemy=session["enemy"], logs=session["game_log"], game_over=session["game_over"])


@app.route("/victory")
def victory():
    """Serves the final celebration screen if the player won."""
    if "player" not in session:
        return redirect(url_for("index"))
    
    # Enforce path protection: if enemy isn't dead, redirect them back to the fight
    enemy_stats = session.get("enemy", {})
    if enemy_stats.get("hp", 1) > 0:
        return redirect(url_for("game"))

    return render_template("GA_Victory.html", player=session["player"], enemy=session["enemy"], logs=session["game_log"])


@app.route("/reset")
def reset():
    """Clears the session configuration and completely restarts game environment initialization."""
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)