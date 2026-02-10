"""
Text-Based Adventure Game - Basic Level
A simple interactive CLI game to practice Python fundamentals:
variables, lists, conditionals, loops, and functions.

Quest: Find the Treasure hidden in the Dark Castle!
"""

import os
import sys
import random


# ============================================================================
# GAME DATA - LOCATIONS, ENEMIES, ITEMS
# ============================================================================

# Dictionary of game locations
LOCATIONS = {
    'village': {
        'name': 'Village',
        'description': 'A quiet village. You can see a forest to the north and a cave to the east.',
        'exits': {'north': 'forest', 'east': 'cave'},
        'enemies': [],
        'items': ['health_potion']
    },
    'forest': {
        'name': 'Dark Forest',
        'description': 'A dark, mysterious forest. Strange sounds echo around you.',
        'exits': {'south': 'village', 'east': 'mountain'},
        'enemies': ['goblin'],
        'items': ['sword']
    },
    'cave': {
        'name': 'Dark Cave',
        'description': 'A cold, damp cave. You hear water dripping in the distance.',
        'exits': {'west': 'village', 'north': 'mountain'},
        'enemies': ['spider'],
        'items': ['shield']
    },
    'mountain': {
        'name': 'Mountain Peak',
        'description': 'You stand on a high mountain peak. An old castle looms ahead.',
        'exits': {'south': 'cave', 'west': 'forest', 'north': 'castle'},
        'enemies': [],
        'items': []
    },
    'castle': {
        'name': 'Dark Castle',
        'description': 'A massive, dark castle. The Dark Lord awaits inside...',
        'exits': {'south': 'mountain'},
        'enemies': ['dark_lord'],
        'items': ['treasure']
    }
}

# Dictionary of enemies
ENEMIES = {
    'goblin': {'health': 30, 'damage': 5, 'name': 'Goblin'},
    'spider': {'health': 25, 'damage': 4, 'name': 'Giant Spider'},
    'dark_lord': {'health': 100, 'damage': 15, 'name': 'Dark Lord'}
}

# Dictionary of items
ITEMS = {
    'health_potion': {'name': 'Health Potion', 'healing': 50},
    'sword': {'name': 'Iron Sword', 'damage': 10},
    'shield': {'name': 'Wooden Shield', 'defense': 5},
    'treasure': {'name': 'Treasure', 'value': 1000}
}


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def clear_screen():
    """Clear the terminal screen."""
    os.system('clear' if os.name != 'nt' else 'cls')


def display_title():
    """Display the game title."""
    print("\n" + "=" * 50)
    print("     ADVENTURE GAME - BASIC EDITION")
    print("=" * 50)


def display_separator():
    """Display a line separator."""
    print("-" * 50)


def pause_game():
    """Pause and wait for user to continue."""
    input("\nPress Enter to continue...")


def show_menu(options):
    """
    Display menu options with numbers.
    Args:
        options: List of menu options (strings)
    """
    for i, option in enumerate(options, 1):
        print(f"  {i}. {option}")
    print()


# ============================================================================
# PLAYER FUNCTIONS
# ============================================================================

def create_player():
    """
    Create a new player with initial stats.
    Returns: Dictionary with player information
    """
    player = {
        'name': '',
        'health': 100,
        'max_health': 100,
        'damage': 5,
        'defense': 0,
        'inventory': [],
        'current_location': 'village',
        'is_alive': True,
        'quest_completed': False
    }
    return player


def get_player_name(player):
    """Get player name from user input and display intro."""
    clear_screen()
    display_title()
    print("\nWelcome, brave adventurer!")
    name = input("What is your name? ").strip()
    
    if not name:
        name = "Hero"
    
    player['name'] = name
    print(f"\nWelcome, {name}!")
    print(f"Health: {player['health']}")
    print(f"Damage: {player['damage']}")
    pause_game()


def display_player_status(player):
    """
    Display player's current status on screen.
    Args:
        player: Player dictionary
    """
    print(f"\n[{player['name']}] HP: {player['health']}/{player['max_health']} | DMG: {player['damage']} | DEF: {player['defense']}")
    print(f"Inventory: {len(player['inventory'])} items")
    if player['inventory']:
        items_names = [ITEMS[item]['name'] for item in player['inventory']]
        print(f"  Items: {', '.join(items_names)}")
    print()


# ============================================================================
# LOCATION & NAVIGATION FUNCTIONS
# ============================================================================

def display_location(player):
    """
    Display current location information.
    Args:
        player: Player dictionary
    """
    current_location = player['current_location']
    location = LOCATIONS[current_location]
    
    print(f"\n=== {location['name']} ===")
    print(location['description'])
    
    # Show available exits
    if location['exits']:
        exits = list(location['exits'].keys())
        print(f"\nExits: {', '.join(exits)}")
    
    # Show items in location
    if location['items']:
        print(f"Items here: {', '.join(location['items'])}")
    
    # Show enemies in location
    if location['enemies']:
        enemies = [ENEMIES[enemy]['name'] for enemy in location['enemies']]
        print(f"⚠️  Enemies here: {', '.join(enemies)}")
    
    print()


def move_to_location(player, direction):
    """
    Move player to a new location.
    Args:
        player: Player dictionary
        direction: Direction to move (north, south, east, west)
    Returns: True if move successful, False otherwise
    """
    current_location = player['current_location']
    location = LOCATIONS[current_location]
    
    direction = direction.lower().strip()
    
    # Check if direction is valid
    if direction not in location['exits']:
        print(f"You can't go {direction} from here.")
        pause_game()
        return False
    
    # Move player to new location
    new_location = location['exits'][direction]
    player['current_location'] = new_location
    
    print(f"You travel {direction}...")
    pause_game()
    return True


# ============================================================================
# INVENTORY & ITEM FUNCTIONS
# ============================================================================

def view_inventory(player):
    """Display player's inventory."""
    clear_screen()
    display_title()
    print("\n=== YOUR INVENTORY ===\n")
    
    if not player['inventory']:
        print("Your inventory is empty.\n")
    else:
        for i, item in enumerate(player['inventory'], 1):
            item_info = ITEMS[item]
            print(f"{i}. {item_info['name']}")
    
    pause_game()


def pickup_item(player, item_id):
    """
    Pick up an item from current location.
    Args:
        player: Player dictionary
        item_id: ID of item to pick up
    Returns: True if successful, False otherwise
    """
    current_location = player['current_location']
    location = LOCATIONS[current_location]
    
    if item_id not in location['items']:
        print("That item is not here.")
        return False
    
    # Check if it's the treasure (quest item)
    if item_id == 'treasure':
        player['inventory'].append(item_id)
        location['items'].remove(item_id)
        player['quest_completed'] = True
        print(f"🎉 You picked up the {ITEMS[item_id]['name']}! You completed the quest!")
        return True
    
    # Add item to inventory and apply effects
    player['inventory'].append(item_id)
    location['items'].remove(item_id)
    
    # Apply item effects
    item = ITEMS[item_id]
    if item_id == 'sword':
        player['damage'] += item['damage']
        print(f"You picked up {item['name']}! Your damage increased by {item['damage']}.")
    elif item_id == 'shield':
        player['defense'] += item['defense']
        print(f"You picked up {item['name']}! Your defense increased by {item['defense']}.")
    elif item_id == 'health_potion':
        print(f"You picked up {item['name']}.")
    
    return True


def use_potion(player):
    """
    Use a health potion from inventory.
    Args:
        player: Player dictionary
    """
    if 'health_potion' not in player['inventory']:
        print("You don't have a health potion.")
        pause_game()
        return
    
    potion = ITEMS['health_potion']
    old_health = player['health']
    player['health'] = min(player['health'] + potion['healing'], player['max_health'])
    healing = player['health'] - old_health
    
    print(f"You drank a health potion and restored {healing} health!")
    player['inventory'].remove('health_potion')
    pause_game()


# ============================================================================
# COMBAT FUNCTIONS
# ============================================================================

def battle(player, enemy_id):
    """
    Simple turn-based combat system: player vs enemy.
    Args:
        player: Player dictionary
        enemy_id: ID of enemy to fight
    Returns: True if player wins, False if player loses
    """
    clear_screen()
    display_title()
    
    enemy = ENEMIES[enemy_id].copy()  # Create a copy of enemy stats
    enemy_name = enemy['name']
    
    print(f"\n⚔️  A {enemy_name} appears!\n")
    print(f"Your HP: {player['health']}")
    print(f"Enemy HP: {enemy['health']}\n")
    
    pause_game()
    
    # Battle loop
    battle_active = True
    turn = 0
    
    while battle_active and player['is_alive']:
        turn += 1
        clear_screen()
        display_title()
        print(f"\n=== TURN {turn} ===\n")
        print(f"Your HP: {player['health']}/{player['max_health']}")
        print(f"{enemy_name}'s HP: {enemy['health']}\n")
        
        options = ['Attack', 'Use Health Potion', 'Run Away']
        show_menu(options)
        
        choice = input("Your action? (1-3): ").strip()
        
        if choice == '1':  # Attack
            # Calculate damage with random variation
            damage_dealt = player['damage'] + random.randint(-2, 2)
            damage_dealt = max(1, damage_dealt)  # Minimum 1 damage
            enemy['health'] -= damage_dealt
            
            print(f"\nYou attack the {enemy_name} for {damage_dealt} damage!")
            
            # Check if enemy is dead
            if enemy['health'] <= 0:
                print(f"\n🎉 You defeated the {enemy_name}!\n")
                pause_game()
                return True
            
            # Enemy attacks back
            enemy_damage = enemy['damage'] - player['defense'] + random.randint(-2, 2)
            enemy_damage = max(1, enemy_damage)  # Minimum 1 damage
            player['health'] -= enemy_damage
            
            print(f"The {enemy_name} attacks you for {enemy_damage} damage!")
            
            # Check if player is dead
            if player['health'] <= 0:
                print(f"\n💀 You have been defeated by the {enemy_name}...\n")
                player['is_alive'] = False
                pause_game()
                return False
            
            pause_game()
        
        elif choice == '2':  # Use potion
            if 'health_potion' in player['inventory']:
                potion = ITEMS['health_potion']
                old_health = player['health']
                player['health'] = min(player['health'] + potion['healing'], player['max_health'])
                healing = player['health'] - old_health
                
                print(f"\nYou used a health potion and restored {healing} health!")
                player['inventory'].remove('health_potion')
                
                # Enemy attacks while you heal
                enemy_damage = enemy['damage'] - player['defense'] + random.randint(-2, 2)
                enemy_damage = max(1, enemy_damage)
                player['health'] -= enemy_damage
                
                print(f"The {enemy_name} attacks you for {enemy_damage} damage!")
                
                if player['health'] <= 0:
                    print(f"\n💀 You have been defeated by the {enemy_name}...\n")
                    player['is_alive'] = False
                    pause_game()
                    return False
                
                pause_game()
            else:
                print("\nYou don't have a health potion!\n")
                pause_game()
        
        elif choice == '3':  # Run away
            if random.random() < 0.5:  # 50% chance to escape
                print(f"\nYou managed to escape from the {enemy_name}!\n")
                pause_game()
                return True
            else:
                print(f"\nYou couldn't escape!\n")
                
                # Enemy attacks while you try to escape
                enemy_damage = enemy['damage'] - player['defense'] + random.randint(-2, 2)
                enemy_damage = max(1, enemy_damage)
                player['health'] -= enemy_damage
                
                print(f"The {enemy_name} attacks you for {enemy_damage} damage!")
                
                if player['health'] <= 0:
                    print(f"\n💀 You have been defeated by the {enemy_name}...\n")
                    player['is_alive'] = False
                    pause_game()
                    return False
                
                pause_game()
        
        else:
            print("\nInvalid choice!\n")
            pause_game()
    
    return False


# ============================================================================
# GAME LOOP FUNCTIONS
# ============================================================================

def game_turn(player):
    """
    Execute one turn of the game.
    Args:
        player: Player dictionary
    Returns: False if player quits, True otherwise
    """
    clear_screen()
    display_title()
    display_player_status(player)
    display_location(player)
    
    options = [
        'Move to another location',
        'View inventory',
        'Pick up an item',
        'Use health potion',
        'View quest status',
        'Quit game'
    ]
    
    show_menu(options)
    choice = input("What do you do? (1-6): ").strip()
    
    if choice == '1':  # Move
        direction = input("Which direction? (north/south/east/west): ").strip().lower()
        move_to_location(player, direction)
    
    elif choice == '2':  # View inventory
        view_inventory(player)
    
    elif choice == '3':  # Pick up item
        current_location = player['current_location']
        location = LOCATIONS[current_location]
        
        if not location['items']:
            print("There are no items here.\n")
            pause_game()
        else:
            print("Items here:")
            for i, item in enumerate(location['items'], 1):
                item_name = ITEMS[item]['name']
                print(f"  {i}. {item_name}")
            
            try:
                item_choice = int(input("\nWhich item? (number): ")) - 1
                if 0 <= item_choice < len(location['items']):
                    item_id = location['items'][item_choice]
                    pickup_item(player, item_id)
                else:
                    print("Invalid choice.")
            except ValueError:
                print("Please enter a number.")
            
            pause_game()
    
    elif choice == '4':  # Use potion
        use_potion(player)
    
    elif choice == '5':  # View quest status
        clear_screen()
        display_title()
        print("\n=== QUEST STATUS ===\n")
        print("Objective: Find the Treasure in the Dark Castle")
        
        if player['quest_completed']:
            print("Status: ✓ COMPLETED!")
        else:
            print("Status: In Progress...")
            print(f"Current Location: {LOCATIONS[player['current_location']]['name']}")
        
        pause_game()
    
    elif choice == '6':  # Quit
        print("\nThanks for playing! Goodbye!\n")
        return False
    
    else:
        print("Invalid choice.\n")
        pause_game()
    
    # Check for enemies in current location
    current_location = player['current_location']
    location = LOCATIONS[current_location]
    
    if location['enemies']:
        for enemy_id in location['enemies']:
            print(f"\n⚠️  A {ENEMIES[enemy_id]['name']} is here!")
            options = ['Fight', 'Don\'t fight (skip turn)']
            show_menu(options)
            
            fight_choice = input("Do you want to fight? (1-2): ").strip()
            
            if fight_choice == '1':
                battle_won = battle(player, enemy_id)
                if battle_won:
                    # Remove defeated enemy from location
                    location['enemies'].remove(enemy_id)
            else:
                print("You skip the fight.\n")
                pause_game()
    
    return player['is_alive']


def game_loop(player):
    """
    Main game loop - continues until player wins or loses.
    Args:
        player: Player dictionary
    """
    while player['is_alive'] and not player['quest_completed']:
        if not game_turn(player):
            break
    
    # Display ending
    if player['quest_completed']:
        clear_screen()
        display_title()
        print("\n" + "=" * 50)
        print("🎉 YOU WON! 🎉")
        print("=" * 50)
        print(f"\nCongratulations, {player['name']}!")
        print("You found the treasure and completed your quest!")
        print("\n" + "=" * 50 + "\n")
    else:
        clear_screen()
        display_title()
        print("\n" + "=" * 50)
        print("💀 GAME OVER 💀")
        print("=" * 50)
        print(f"\n{player['name']} has fallen in battle.")
        print("Better luck next time!\n")
        print("=" * 50 + "\n")


def start_game():
    """Initialize and start the game."""
    player = create_player()
    get_player_name(player)
    game_loop(player)


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    try:
        start_game()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Goodbye!\n")
        sys.exit(0)
