import random
import time
from datetime import datetime
import json

print("Welcome to Dungeon Adventure RPG")
# --- PLAYER SETUP ---
player = input("Enter your name, warrior: ")

player_health = 100
player_max_health = 100

player_mana = 50
player_max_mana = 50

player_magic_damage = 10
player_sword_damage = 10

# --- PLAYER STATS ---
player_crit_chance = 0.2     # 20%
player_dodge_chance = 0.1    # 10%
player_bonus_damage = 0      # from gear

player_sword = "Basic Sword"
player_wand = "Basic Wand"

player_crit_chance += 0.05
player_dodge_chance += 0.05
player_bonus_damage += 5

chapter = 1

crystal_fragments = 0
crystals = 0
gems = 0


# --- LEGENDARY INVENTORY ---
legendary_items = []

# --- BONUS STATS FROM LEGENDARIES ---
player_bonus_damage = 0
player_bonus_crit = 0
player_bonus_dodge = 0

hunger = 100
last_hunger_time = datetime.now()

xp = 0
gold = 0
level = 1

inventory = {
    "Potion": 2,
    "Food": 2
}

spells = {
    "Fireball": {"mana": 10, "damage": (10, 20), "effect": "burn"},
    "Lightning": {"mana": 20, "damage": (20, 30), "effect": "stun"},
    "Ice Spike": {"mana": 15, "damage": (15, 25), "effect": "freeze"},
    "Inferno": {"mana": 30, "damage": (30, 50), "effect": "burn"}
}

unlocked_spells = ["Fireball", "Lightning", "Ice Spike", "Inferno"]

print("Loading...")
time.sleep(0.5)
# ------------ HUNGER SYSTEM -----------------
def update_hunger():
    global hunger, last_hunger_time

    now = datetime.now()
    diff = (now - last_hunger_time).total_seconds()

    if diff >= 150:  # 2.5 minutes = 150 seconds
        hunger -= 10
        hunger = max(0, hunger)
        last_hunger_time = now
        print(f"\n🍗 Hunger decreased! Current hunger: {hunger}")

        if hunger == 0:
            print("💀 You starved!")
            exit()


print("Getting Resource Packs")
time.sleep(0.5)
# ------ LEGEND LOOT -----------

def story_intro():
    print("\n🌍 === ECHOES OF THE FORGOTTEN REALM === 🌍\n")
    time.sleep(1)

    print("Long ago, the world was protected by the light's Paradox Prism...")
    time.sleep(1.5)

    print("But one day... it shattered.")
    time.sleep(1.5)

    print("Darkness spread. Kingdoms fell. Creatures turned hostile.\n")
    time.sleep(1.5)

    print("You awaken with no memory...")
    time.sleep(1.5)

    print("A strange mark glows on your hand.\n")
    time.sleep(1.5)

    print("A voice whispers:")
    time.sleep(1)

    print('"You are the last Echo... restore what was lost."\n')
    time.sleep(2)


def get_legendary():
    global player_bonus_damage, player_bonus_crit, player_bonus_dodge

    loot_table = [
        {"name": "Flame Sword 🔥", "type": "damage", "value": 10},
        {"name": "Storm Wand ⚡", "type": "crit", "value": 0.10},
        {"name": "Shadow Cloak 🌑", "type": "dodge", "value": 0.10},
        {"name": "Dragon Armor 🐉", "type": "damage", "value": 15},
        {"name": "Ring of Precision 🎯", "type": "crit", "value": 0.15}
    ]

    item = random.choice(loot_table)
    legendary_items.append(item["name"])

    print(f"\n🏆 LEGENDARY LOOT FOUND: {item['name']}!")

    # APPLY BONUS
    if item["type"] == "damage":
        player_bonus_damage += item["value"]

    elif item["type"] == "crit":
        player_bonus_crit += item["value"]

    elif item["type"] == "dodge":
        player_bonus_dodge += item["value"]


print("20%")
time.sleep(0.5)
# ------------- FOOD ---------------
def use_food():
    global hunger

    if inventory.get("Food", 0) > 0:
        inventory["Food"] -= 1
        hunger = min(100, hunger + 30)
        print("🍎 You ate food! Hunger restored +30")
    else:
        print("No food!")


print("30%")
time.sleep(0.5)
# --------- SHOW STATUS ----------
def show_status():
    print("\n==============================")
    print(f"🧙 Player: {player}")
    print(f"❤️ Health: {player_health}/{player_max_health}")
    print(f"🔷 Mana: {player_mana}/{player_max_mana}")
    print(f"🍗 Hunger: {hunger}/100")
    print(f"💰 Gold: {gold}")
    print(f"xx XP: {xp}")
    print(f"xx Level: {level}")
    print(f"⚔️ Sword: {player_sword}")
    print(f"🪄 Wand: {player_wand}")
    print(f"🎒 Inventory: {inventory}")
    print(f"L: Legend Loot: {legendary_items}")
    print(f"C: Bonus Critical Hit: {player_bonus_crit}")
    print(f"D: Bonus Damage: {player_bonus_damage}")
    print("==============================\n")


print("40%")
time.sleep(0.5)
# --------- EXPLORE -------------
def explore():
    global gold

    update_hunger()

    print("\n🧭 Exploring the world...")
    time.sleep(1)

    event = random.randint(1, 100)

    # 50% TREASURE
    if event <= 50:
        print("🎁 You found a treasure!")

        if random.choice([True, False]):
            food_found = random.randint(1, 3)
            inventory["Food"] = inventory.get("Food", 0) + food_found
            print(f"🍗 Found {food_found} food!")
        else:
            gold_found = random.randint(20, 50)
            gold += gold_found
            print(f"💰 Found {gold_found} gold!")

    # 30% ENEMY
    elif event <= 80:
        print("⚔️ An enemy appears!")
        fight()

    # 20% NOTHING
    else:
        print("🌲 Nothing happened...")


print("50%")
time.sleep(0.5)
# ------ SAVE/LOAD -------------
def save_game():
    data = {
        "player": player,
        "player_health": player_health,
        "player_max_health": player_max_health,
        "player_mana": player_mana,
        "player_max_mana": player_max_mana,

        "player_sword_damage": player_sword_damage,
        "player_magic_damage": player_magic_damage,

        "player_crit_chance": player_crit_chance,
        "player_dodge_chance": player_dodge_chance,

        "player_bonus_damage": player_bonus_damage,
        "player_bonus_crit": player_bonus_crit,
        "player_bonus_dodge": player_bonus_dodge,

        "gold": gold,
        "xp": xp,
        "level": level,

        "inventory": inventory,
        "legendary_items": legendary_items,

        "unlocked_spells": unlocked_spells,

        "hunger": hunger
    }

    with open("savegame.json", "w") as f:
        json.dump(data, f)

    print("💾 Game Saved!")


print("60%")
time.sleep(0.5)
def load_game():
    global player, player_health, player_max_health
    global player_mana, player_max_mana
    global player_sword_damage, player_magic_damage
    global player_crit_chance, player_dodge_chance
    global player_bonus_damage, player_bonus_crit, player_bonus_dodge
    global gold, xp, level
    global inventory, legendary_items, unlocked_spells
    global hunger

    try:
        with open("savegame.json", "r") as f:
            data = json.load(f)

        player = data["player"]
        player_health = data["player_health"]
        player_max_health = data["player_max_health"]

        player_mana = data["player_mana"]
        player_max_mana = data["player_max_mana"]

        player_sword_damage = data["player_sword_damage"]
        player_magic_damage = data["player_magic_damage"]

        player_crit_chance = data["player_crit_chance"]
        player_dodge_chance = data["player_dodge_chance"]

        player_bonus_damage = data["player_bonus_damage"]
        player_bonus_crit = data["player_bonus_crit"]
        player_bonus_dodge = data["player_bonus_dodge"]

        gold = data["gold"]
        xp = data["xp"]
        level = data["level"]

        inventory = data["inventory"]
        legendary_items = data["legendary_items"]

        unlocked_spells = data["unlocked_spells"]

        hunger = data["hunger"]

        print("📂 Game Loaded Successfully!")

    except FileNotFoundError:
        print("❌ No save file found!")


print("70%")
time.sleep(0.5)
# --- WAND SYSTEM ---
def choose_wand():
    global player_magic_damage, player_mana, player_max_mana, player_wand

    print("\nChoose your wand:")
    print("1. Ash Wand (Magic +15)")
    print("2. Holly Wand (Mana +30)")

    choice = input("> ")

    if choice == "1":
        player_magic_damage += 15
        player_wand = "Ash Wand"
        print("🔥 Ash Wand selected! Strong magic attacks!")

    elif choice == "2":
        player_mana += 30
        player_max_mana += 30
        player_wand = "Holly Wand"
        print("✨ Holly Wand selected! More mana!")

    else:
        player_wand = "Basic Wand"
        print("Default wand given.")


print("80%")
time.sleep(0.5)
# -------- WAND SHOP ----------
def wand_shop():
    global gold, player_magic_damage
    global player_wand

    print("\n🪄 Wand Shop")
    print("1. Upgrade Wand (+10 magic) - 50 gold")
    print("2. Elder Wand - 150 gold")
    print("3. Exit")

    choice = input("> ")

    if choice == "1" and gold >= 50:
        gold -= 50
        player_magic_damage += 10
        print("✨ Wand upgraded!")

    elif choice == "2" and gold >= 150:
        gold -= 150
        player_magic_damage += 20
        print("Hello Elder! ")
        player_wand = "Elder Wand"


print("90%")
time.sleep(0.5)
# --- SWORD SYSTEM ---
def choose_sword():
    global player_sword_damage, player_sword

    print("\nChoose your sword:")
    print("1. Iron Sword (+10 damage)")
    print("2. Steel Sword (+15 damage)")
    print("3. Diamond Sword (+20 damage)")

    choice = input("> ")

    if choice == "1":
        player_sword_damage += 7
        player_sword = "Iron Sword"
        print("⚔️ Iron Sword equipped!")

    elif choice == "2":
        player_sword_damage += 10
        player_sword = "Steel Sword"
        print("⚔️ Steel Sword equipped!")

    elif choice == "3":
        player_sword_damage += 15
        player_sword = "Diamond Sword"
        print("⚔️ Diamond Sword equipped!")

    else:
        player_sword = "Basic Sword"
        print("Default sword given.")


print("Resource packs loaded")
time.sleep(0.5)
# --------- SWORD SHOP ----------
def sword_shop():
    global gold, player_sword_damage

    print("\n⚔️ Sword Shop")
    print("1. Upgrade Sword (+10 damage) - 50 gold")
    print("2. Exit")

    choice = input("> ")

    if choice == "1" and gold >= 50:
        gold -= 50
        player_sword_damage += 10
        print("⚔️ Sword upgraded!")


print("Preparing the system")
time.sleep(0.5)
# --------- SHOP -----------
def shop():
    global gold, player_sword_damage, player_magic_damage
    global player_crit_chance, player_dodge_chance
    global player_max_health, player_max_mana

    print("\n🏪 === SHOP ===")
    print(f"💰 Gold: {gold}")

    print("\n--- BASIC ---")
    print("1. Potion (20 gold)")
    print("2. Food (15 gold)")

    print("\n--- WEAPONS ---")
    print("3. ⚔️ Sword Upgrade (+5 dmg) - 50 gold")
    print("4. 🪄 Wand Upgrade (+5 magic) - 50 gold")

    print("\n--- STATS ---")
    print("5. 🎯 Crit Boost (+5%) - 80 gold")
    print("6. 💨 Dodge Boost (+5%) - 80 gold")
    print("7. ❤️ Max Health +25 - 100 gold")
    print("8. 🔷 Max Mana +20 - 100 gold")

    print("\n--- SPECIAL ---")
    print("9. 🎁 Mystery Legendary (200 gold)")

    print("\n10. Exit")

    choice = input("> ")

    # --- BASIC ---
    if choice == "1" and gold >= 20:
        inventory["Potion"] += 1
        gold -= 20
        print("🧪 Potion bought!")

    elif choice == "2" and gold >= 15:
        inventory["Food"] = inventory.get("Food", 0) + 1
        gold -= 15
        print("🍗 Food bought!")

    # --- WEAPONS ---
    elif choice == "3" and gold >= 50:
        player_sword_damage += 5
        gold -= 50
        print("⚔️ Sword upgraded!")

    elif choice == "4" and gold >= 50:
        player_magic_damage += 5
        gold -= 50
        print("🪄 Wand upgraded!")

    # --- STATS ---
    elif choice == "5" and gold >= 80:
        player_crit_chance = min(player_crit_chance + 0.05, 0.5)
        gold -= 80
        print("🎯 Crit increased!")

    elif choice == "6" and gold >= 80:
        player_dodge_chance = min(player_dodge_chance + 0.05, 0.4)
        gold -= 80
        print("💨 Dodge increased!")

    elif choice == "7" and gold >= 100:
        player_max_health += 25
        gold -= 100
        print("❤️ Health increased!")

    elif choice == "8" and gold >= 100:
        player_max_mana += 20
        gold -= 100
        print("🔷 Mana increased!")

    # --- LEGENDARY ---
    elif choice == "9" and gold >= 200:
        gold -= 200
        print("🎲 Opening mystery loot...")
        get_legendary()

    elif choice == "10":
        return

    else:
        print("❌ Not enough gold or invalid choice!")


print("30%")
time.sleep(0.5)
# --- ENEMY ---
def create_enemy(boss=False):
    if boss:
        bosses = [
            ("Goblin King 👑", 250, 20),
            ("Orc Warlord 🪓", 320, 25),
            ("Dark Sorcerer 🧙‍♂️", 400, 30),
            ("Shadow Dragon 🐉", 500, 35),
            ("Demon Overlord 😈", 650, 40)
        ]
        return random.choice(bosses)

    enemies = ["Goblin", "Skeleton", "Orc", "Shadow Beast"]
    name = random.choice(enemies)
    health = random.randint(80, 150)
    damage = random.randint(10, 20)
    return name, health, damage


print("40%")
time.sleep(0.5)
# --------- LEVEL UP ----------
def check_level_up():
    global xp, level, player_max_health, player_max_mana, player_magic_damage, player_sword_damage, player_health, player_mana

    while xp >= level * 50:
        xp -= level * 50
        level += 1

        player_max_health += 25
        player_health = player_max_health

        player_max_mana += 15
        player_mana = player_max_mana

        player_magic_damage += 5
        player_sword_damage += 5

        print(f"\n🌟 LEVEL UP! You are now level {level}!")
        print("💪 Stats increased!")

        # Unlock spells
    if level == 2:
        unlocked_spells.append("Lightning")
        print("⚡ Lightning unlocked!")

    elif level == 3:
        unlocked_spells.append("Ice Spike")
        print("❄️ Ice Spike unlocked!")

    elif level == 5:
        unlocked_spells.append("Inferno")
        print("🔥 Inferno unlocked!")


print("50%")
time.sleep(0.5)
# --- COMBAT ---
def fight(boss=False):
    global player_health, player_mana, gold, xp, crystal_fragments

    # --- BOSS SETUP ---
    if boss:
        bosses = [
            {"name": "Goblin King 👑", "hp": 250, "dmg": 20, "ability": "rage", "resist": "none", "weak": "fire"},
            {"name": "Orc Warlord 🪓", "hp": 320, "dmg": 25, "ability": "smash", "resist": "ice", "weak": "lightning"},
            {"name": "Dark Sorcerer 🧙", "hp": 400, "dmg": 30, "ability": "drain", "resist": "lightning", "weak": "ice"},
            {"name": "Shadow Dragon 🐉", "hp": 500, "dmg": 35, "ability": "fire", "resist": "fire", "weak": "ice"},
            {"name": "Demon Overlord 😈", "hp": 650, "dmg": 40, "ability": "doom", "resist": "none", "weak": "none"}
        ]

        boss_data = random.choice(bosses)
        enemy = boss_data["name"]
        enemy_health = boss_data["hp"]
        enemy_damage = boss_data["dmg"]
        ability = boss_data["ability"]
        resistance = boss_data["resist"]
        weakness = boss_data["weak"]

        print(f"\n🔥 BOSS FIGHT: {enemy} 🔥")

    else:
        enemy, enemy_health, enemy_damage = create_enemy()
        ability = None
        resistance = random.choice(["fire", "ice", "lightning", "none"])
        weakness = random.choice(["fire", "ice", "lightning", "none"])

    print(f"🛡️ Resistance: {resistance} | 💥 Weakness: {weakness}")

    enemy_status = {"burn": 0, "freeze": 0, "stun": 0}
    phase2 = False

    while enemy_health > 0 and player_health > 0:
        # --- TOTAL STATS (WITH LEGENDARIES) ---
        total_crit = player_crit_chance + player_bonus_crit
        total_dodge = player_dodge_chance + player_bonus_dodge
        total_damage = player_bonus_damage

        # --- STATUS EFFECTS ---
        if enemy_status["burn"] > 0:
            enemy_health -= 5
            enemy_status["burn"] -= 1
            print("🔥 Burn deals 5 damage!")

        if enemy_status["freeze"] > 0:
            enemy_status["freeze"] -= 1
            print("❄️ Enemy slowed!")

        if enemy_status["stun"] > 0:
            enemy_status["stun"] -= 1
            print("⚡ Enemy stunned!")
            enemy_skip = True
        else:
            enemy_skip = False

        print(f"\n❤️ {player_health} | 🔷 {player_mana} | 🍗 {hunger}")
        print(f"{enemy} HP: {enemy_health}")

        print("1. Sword")
        print("2. Spell")
        print("3. Potion")
        print("4. Spare (Story Choice)")

        choice = input("> ")

        # --- PLAYER TURN ---
        if choice == "1":
            if random.random() < player_dodge_chance:
                print("💨 Enemy dodged!")
            else:
                dmg = player_sword_damage + player_bonus_damage + random.randint(5, 15)

                if random.random() < player_crit_chance:
                    dmg *= 2
                    print("🎯 CRIT!")

                enemy_health -= dmg
                print(f"⚔️ {dmg} damage")

        elif choice == "2":
            print("Spells:", unlocked_spells)
            spell = input("> ")

            if spell in unlocked_spells:
                data = spells[spell]

                if player_mana >= data["mana"]:
                    player_mana -= data["mana"]

                    if random.random() < 0.1:
                        print("💨 Spell dodged!")
                        continue

                    dmg = random.randint(*data["damage"]) + player_magic_damage + player_bonus_damage

                    effect = data["effect"]

                    # RESIST
                    if resistance == effect:
                        dmg *= 0.5
                        print("🛡️ Resisted!")

                    # WEAKNESS
                    if weakness == effect:
                        dmg *= 1.5
                        print("💥 Weakness hit!")

                    if random.random() < player_crit_chance:
                        dmg *= 2
                        print("🎯 SPELL CRIT!")

                    dmg = int(dmg)
                    enemy_health -= dmg

                    print(f"{spell} → {dmg}")

                    # EFFECTS
                    if effect == "burn":
                        enemy_status["burn"] = 3
                    elif effect == "freeze":
                        enemy_status["freeze"] = 2
                    elif effect == "stun":
                        enemy_status["stun"] = 1

                else:
                    print("No mana!")
                    continue

        elif choice == "3":
            if inventory.get("Potion", 0) > 0:
                player_health = min(player_max_health, player_health + 40)
                inventory["Potion"] -= 1
                print("🧪 Healed!")
            else:
                print("No potions!")
                continue
        elif choice == "4":
            if boss:
                print("\n🤝 You try to spare the boss...")

                if random.random() < 0.5:
                    print("✨ The boss is freed from darkness!")
                    print("💎 You gain a Crystal Fragment peacefully!")
                    crystal_fragments += 1
                    return

                else:
                    print("❌ It refuses... the fight continues!")
            else:
                print("Enemy runs away!")
                return

        else:
            continue

        # --- PHASE 2 ---
        if boss and not phase2 and enemy_health <= boss_data["hp"] // 2:
            phase2 = True
            enemy_damage += 15
            print("⚠️ PHASE 2!")
            print("Face the wrath of bosses in their second phase!!")

        # --- ENEMY TURN ---
        if enemy_health > 0 and not enemy_skip:

            if random.random() < player_dodge_chance:
                print("💨 You dodged!")
                continue

            dmg = enemy_damage

            if enemy_status["freeze"] > 0:
                dmg -= 5

            if random.random() < 0.15:
                dmg *= 2
                print("💥 Enemy CRIT!")

            if boss:
                if ability == "rage":
                    dmg += 10


                elif ability == "smash":
                    player_health -= dmg
                elif ability == "drain":
                    player_health -= dmg
                    enemy_health += 20
                elif ability == "fire":
                    player_health -= dmg + 15
                elif ability == "doom":
                    player_health -= dmg + random.randint(10, 30)

            player_health -= dmg
            print(f"{enemy} hits {dmg}")

    # --- RESULT ---
    if player_health > 0:
        reward_gold = random.randint(50, 100) if boss else random.randint(20, 50)
        reward_xp = random.randint(50, 100) if boss else random.randint(20, 40)

        print(f"\n🎉 Defeated {enemy}!")
        print(f"+{reward_gold} gold, +{reward_xp} XP")

        # 🎁 Legendary drop chance (20% normal, 50% boss)
        drop_chance = 0.5 if boss else 0.2

        if random.random() < drop_chance:
            get_legendary()

        gold += reward_gold
        xp += reward_xp

        check_level_up()

    else:
        print("\n💀 YOU DIED!")
        exit()


print("60%")
time.sleep(0.5)
# ----------- INVENTORY ------------
def show_inventory():
    print("\n🎒 Inventory:", inventory)
    print(f"🍗 Hunger: {hunger}")

    print("1. Eat Food")
    print("2. Exit")

    choice = input("> ")

    if choice == "1":
        use_food()

print("98%")
print('Almost there')
time.sleep(0.5)


def obtain_crystals():
    global crystal_fragments

    if crystal_fragments == 0:
        print("Crystal fragments - CH--1: 0")
        print("You need to grind more to earn crystal fragments")
        print("Earn 9 crystal fragments to make a complete crystal.")
    else:
        print(f"You have {crystal_fragments} crystal fragments")






# ********* BOSS FIGHT **********
def boss_fight():
    global chapter

    print("\n🔥⚠️ BOSS FIGHT INITIATED ⚠️🔥")

    bosses = {
        1: ("Weeping Guardian 🌲", 200, 15),
        2: ("Ice Titan ❄️", 280, 20),
        3: ("Sand Phantom 🏜️", 320, 22),
        4: ("Fallen King 👑", 350, 25),
        5: ("Shadow Self 🌑", 400, 30),
        6: ("Void Serpent 🌀", 450, 32),
        7: ("Flame Dragon 🔥", 500, 35),
        8: ("Drowned Queen 🌊", 550, 38),
        9: ("Storm God ⚡", 600, 40),
        10: ("The Creator 👁️", 700, 45)
    }

    if chapter in bosses:
        name, health, damage = bosses[chapter]

        print(f"\n👑 CHAPTER {chapter} BOSS: {name}")
        if chapter == 1:
            print("\n🌲 The Guardian cries...")
            print('"Why... does it hurt..."')

        elif chapter == 4:
            print("\n👑 Fallen King:")
            print('"You betrayed us..."')

        elif chapter == 5:
            print("\n🌑 Your Shadow:")
            print('"I am YOU like you see me..."')

        elif chapter == 10:
            print("\n👁️ The Creator:")
            print('"You were the one who broke this world..."')

        fight(boss=True)

        print(f"\n✨ You obtained a Crystal Fragment!")

        chapter += 1

    else:
        print("🎉 You have defeated all bosses!")
    if chapter > 10:
        print("\n🌟 FINAL CHOICE:")

        print("1. Restore the Heart of Light")
        print("2. Take its power")

        ending = input("> ")

        if ending == "1":
            print("\n😇 GOOD ENDING: The world is saved...")
            exit()
        else:
            print("\n😈 EVIL ENDING: You become the ruler of darkness..."
                  "\n😈 And another echo appears...Indulge in to CHAPTER 2: Release Date -- 15 June 2026")

        exit()

def game():
    age = int(input("Please enter your age: "))

    if age <= 3:
        print("Ooh... You are too young bro!\nCome back after 6 years, to play this game. ")
        exit()

    elif age > 3 and age <= 23:
        print("You are good to go.")

    elif age > 24 and age < 67:
        print("You are old, but I'll let you play.")

    else:
        print("YOU ARE TOO OLD. I will not let you play, as it is bad for your health....")
        exit()

    print("1. New Game")
    print("2. Load Game")

    start_choice = input("> ")

    if start_choice == "2":
        load_game()
    else:
        print("Starting new game...")
        story_intro()

    choose_wand()
    choose_sword()

    time.sleep(2)

    while True:
        update_hunger()
        time.sleep(2.5)
        print("\n--- MAIN MENU ---")
        print("1. Explore")
        print("2. General Shop")
        print("3. Inventory")
        print("4. Wand Shop")
        print("5. Sword Shop")
        print("6. Boss Fight")
        print("8. 💾 Save Game")
        print("9. 📂 Load Game")
        print("10. Quit")

        choice = input("> ")

        if choice == "1":
            explore()
            print("Preparing the NPC's...")
            time.sleep(2)
            show_status()

        elif choice == "2":
            shop()
            time.sleep(2)
            show_status()

        elif choice == "3":
            show_inventory()
            time.sleep(2)
            show_status()

        elif choice == "4":
            wand_shop()
            time.sleep(2)
            show_status()

        elif choice == "5":
            sword_shop()
            time.sleep(2)
            show_status()

        elif choice == "6":
            boss_fight()
            time.sleep(2)
            show_status()

        elif choice == "8":
            save_game()
            time.sleep(2)

        elif choice == "9":
            load_game()
            time.sleep(2)

        elif choice == "10":
            print(f'Bye {player}...'
                  "\tThe Echo still remains... in the dark.")



# --- START ---
game()
time.sleep(0.5)
