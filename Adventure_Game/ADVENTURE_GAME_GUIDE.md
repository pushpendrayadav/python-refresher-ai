# Text-Based Adventure Game - Basic Edition

## 📖 Project Overview

This is a **beginner-friendly text-based adventure game** designed to teach fundamental Python concepts:
- **Variables**: Player stats, game state
- **Lists**: Inventory, locations, enemies
- **Dictionaries**: Game data (locations, enemies, items)
- **Conditionals**: Decision-making, win/lose conditions
- **Loops**: Game loop, battle loop
- **Functions**: Modular code organization

## 🎮 How to Play

```bash
python3 adventure_game.py
```

### Game Objective
**Find the Treasure hidden in the Dark Castle!**

### Core Mechanics

1. **Movement**: Navigate between 5 locations
2. **Combat**: Fight enemies to progress
3. **Inventory**: Collect items for stat bonuses
4. **Health Management**: Use potions to survive

## 🗺️ Game Map

```
                  [Castle] - FINAL BOSS
                      ↑
        [Forest] ← [Mountain] → [Cave]
            ↓                      ↓
        [Village] ← → ← → ← → ← →[start]
```

### Locations

| Location | Enemies | Items | Purpose |
|----------|---------|-------|---------|
| **Village** | None | Health Potion | Starting point |
| **Forest** | Goblin | Iron Sword | Get damage boost |
| **Cave** | Spider | Wooden Shield | Get defense boost |
| **Mountain** | None | - | Travel point |
| **Castle** | Dark Lord | Treasure | **Quest Goal!** |

## 🎯 Game Strategy

1. **Start at Village** - Pick up the health potion
2. **Visit Forest** - Get the sword (damage +10)
3. **Visit Cave** - Get the shield (defense +5)
4. **Go to Mountain** - Travel to castle
5. **Fight Dark Lord** - Use your equipment and potions
6. **Claim Treasure** - Win the game!

## 🛠️ Python Concepts Demonstrated

### Variables
```python
player = {
    'name': '',
    'health': 100,
    'damage': 5,
    'inventory': []
}
```

### Lists
```python
inventory = ['sword', 'shield', 'health_potion']
for item in inventory:
    print(item)
```

### Dictionaries
```python
locations = {
    'village': {'name': 'Village', 'exits': {'north': 'forest'}},
    'forest': {'name': 'Forest', 'exits': {'south': 'village'}}
}
```

### Conditionals
```python
if player['health'] <= 0:
    player['is_alive'] = False
elif player['health'] < 30:
    use_potion(player)
```

### Loops
```python
while player['is_alive'] and not player['quest_completed']:
    game_turn(player)
```

### Functions
```python
def battle(player, enemy_id):
    """Simple turn-based combat."""
    # ... combat logic
    return True  # if player wins
```

## 📊 Game Features

### Character Stats
- **HP (Health)**: Reduced by enemy attacks
- **DMG (Damage)**: Increased by sword, determines attack power
- **DEF (Defense)**: Increased by shield, reduces damage taken

### Combat System
- **Turn-based**: Player and enemy take turns
- **Damage Calculation**: `damage + random(-2 to 2) - defense`
- **Actions**: Attack, Use Potion, Run Away
- **Escape Chance**: 50% success rate

### Inventory System
- **Pick up items**: Find them in locations
- **Use potions**: Restore 50 HP
- **Equipment**: Sword and shield provide permanent bonuses
- **Quest items**: Treasure completes the game

## 🏆 Win/Lose Conditions

### Win ✅
- Collect the Treasure from the Dark Castle

### Lose ❌
- Health drops to 0 or below

## 💾 Code Structure

```
adventure_game.py
├── Game Data (LOCATIONS, ENEMIES, ITEMS)
├── Utility Functions (clear_screen, pause_game, etc.)
├── Player Functions (create_player, get_player_name, etc.)
├── Location Functions (display_location, move_to_location, etc.)
├── Inventory Functions (pickup_item, use_potion, etc.)
├── Combat Functions (battle, calculate_damage, etc.)
├── Game Loop Functions (game_turn, game_loop, etc.)
└── Entry Point (main)
```

## 🚀 Learning Outcomes

By completing this project, you will:
1. ✅ Practice writing and using functions
2. ✅ Work with dictionaries and lists
3. ✅ Use conditionals for game logic
4. ✅ Implement loops for game flow
5. ✅ Understand game state management
6. ✅ Create interactive user interfaces
7. ✅ Implement turn-based mechanics

## 🔧 Customization Ideas

### Easy Extensions
- [ ] Add more locations
- [ ] Add more enemy types
- [ ] Add more items
- [ ] Increase starting inventory

### Medium Extensions
- [ ] Save/Load game functionality
- [ ] Multiple difficulty levels
- [ ] NPC dialogue system
- [ ] Quest log with multiple quests

### Hard Extensions
- [ ] Procedurally generated dungeons
- [ ] Experience and leveling system
- [ ] Shop/trading system
- [ ] Multiple endings based on choices

## 📝 Tips for Learning

1. **Read the code**: Understand each function's purpose
2. **Trace execution**: Follow the flow from start_game() to end
3. **Modify values**: Change health, damage, enemy stats
4. **Add features**: Implement the customization ideas above
5. **Experiment**: Try different movement paths and strategies

## 🐛 Troubleshooting

**Game crashes?**
- Make sure you enter valid numbers for menu choices
- Make sure you enter valid directions (north, south, east, west)

**Can't defeat enemies?**
- Collect the sword and shield first for stat bonuses
- Stock up on health potions
- Use healing potions during combat

**Can't find the treasure?**
- Follow the strategy above
- Visit all locations in order

---

**Happy adventuring! 🏰⚔️🗡️**
