# Cipher Memory Adventure Game

A text-based adventure game that demonstrates advanced integration with the Cipher MCP (Model Context Protocol) server, showcasing memory storage, pattern analysis, and adaptive gameplay features.

## Features

🧠 **Cipher Memory Integration**
- Stores player actions and decisions in memory
- Learns from player behavior patterns
- Adapts hints and responses based on playing style

🎮 **Adaptive Gameplay**
- Hints adjust based on player investigation depth
- Navigation assistance scales with exploration patterns
- Personalized commentary based on player behavior

📊 **Pattern Analysis**
- Analyzes navigation preferences (systematic vs exploratory)
- Tracks investigation tendencies (thorough vs surface-level)
- Learns from command usage patterns

## Files Structure

```
src/
├── adventure_game.py           # Core game engine and world
├── cipher_memory_integration.py # Cipher MCP integration layer
└── game_runner_with_cipher.py   # Enhanced game with full integration

game-data/                      # Game save files and memory storage
data/                          # Cipher database files
```

## Game World

Explore an ancient library filled with:
- **6 Unique Locations**: Entrance, Great Hall, Library, Corridor, Secret Room, Tower
- **Items to Collect**: Brass key, scholarly notes, magnifying glass, etc.
- **Clues to Discover**: Hidden riddles, ancient symbols, astronomical patterns
- **Interactive Objects**: Portraits, bookshelves, telescopes, artifacts

## Cipher Integration Features

### Memory Storage
- Player movements and location changes
- Item acquisitions and discoveries
- Clue investigations and puzzle attempts
- Command history and learning patterns

### Adaptive Systems
- **Hint Levels**: Basic, Standard, Detailed (adapts to player needs)
- **Navigation Assistance**: Suggests exploration strategies
- **Puzzle Support**: Provides contextual hints based on player style

### Pattern Recognition
- **Navigation Patterns**: Tracks methodical vs random exploration
- **Investigation Depth**: Monitors thoroughness of searches
- **Learning Speed**: Adapts to how quickly players learn commands

## Usage

### Running the Enhanced Game

```bash
# Run the full Cipher-integrated game
python src/game_runner_with_cipher.py
```

### Available Commands

**Basic Commands:**
- `go north/east/south/west/up/down` - Move between locations
- `take [item]` - Pick up items
- `examine [object]` - Investigate objects for clues
- `inventory` - Show collected items

**Cipher Features:**
- `hints` - Show adaptive hints based on your play style
- `memory` - View Cipher memory statistics
- `analyze` - Detailed behavior pattern analysis
- `help` - Show available commands

**Control:**
- `quit` - End the game with session summary

## Cipher MCP Server Integration

The game demonstrates several Cipher MCP capabilities:

### Memory Operations
```python
# Store player actions
cipher_memory = {
    "interaction": "Player moved north to great_hall",
    "knowledgeInfo": {"domain": "gameplay", "codePattern": "navigation_behavior"},
    "context": {"sessionId": session_id, "game_phase": "exploration"},
    "memoryMetadata": {"projectId": "cipher_adventure_game", "source": "game"}
}
```

### Reasoning Analysis
```python
# Extract reasoning patterns from player input
reasoning_data = {
    "userInput": player_command,
    "options": {
        "extractExplicit": True,
        "extractImplicit": True,
        "includeMetadata": True
    }
}
```

### Memory Search
```python
# Find relevant gameplay information
search_data = {
    "query": "puzzle solving patterns and clues",
    "top_k": 5,
    "similarity_threshold": 0.6,
    "include_metadata": True
}
```

## Example Gameplay Session

```
🧠 Enhanced Cipher Memory Adventure Game Initialized
Features: Memory storage, pattern analysis, adaptive hints
==================================================

Enter your name, adventurer: Alex

Welcome, Alex! Your adventure begins...
🧠 Cipher is analyzing your play style to provide personalized hints.

You stand at the entrance of an ancient library. Dust motes dance in the dim light filtering through stained glass windows. A large oak door stands to your north, and a narrow corridor disappears to the east.

🧠 What do you do? > go north

The great hall stretches before you, filled with towering bookshelves that reach to the vaulted ceiling. A grand fireplace dominates one wall, and above it hangs a mysterious portrait.
✨ You found: brass_key, dusty_book
📦 Added to inventory. (+20 points)

🧠 What do you do? > examine portrait
The portrait shows an elderly librarian with intense eyes. Behind the painting, you notice small engravings that might be part of a combination lock.
💭 Adaptive hint: Compare similar objects across rooms for pattern recognition.

🧠 What do you do? > hints

🧠 Cipher Analysis (Confidence: 0.45):
• Navigation style: methodical exploration
• Investigation depth: thorough investigation
• Learning speed: quick learning

🎯 Navigation Hint: Some rooms might be hidden or require special access.
🧩 Puzzle Hint: Compare similar objects across rooms for pattern recognition.
```

## Real Cipher MCP Integration

To actually use the Cipher MCP server tools, replace the mock implementations with real MCP calls:

```python
# Real memory storage call
from mcp import call_tool

memory_result = call_tool("cipher", "cipher_extract_and_operate_memory", {
    "interaction": game_action_data,
    "context": current_game_context,
    "memoryMetadata": game_metadata
})

# Real memory search
search_result = call_tool("cipher", "cipher_memory_search", {
    "query": "puzzle hints for " + player_pattern,
    "top_k": 5,
    "similarity_threshold": 0.7
})
```

## Requirements

- Python 3.7+
- Cipher MCP server configured and running
- Access to MCP tool calling capabilities

## Configuration

The game uses these Cipher MCP server settings:
- Session tracking with unique IDs
- Pattern-based memory organization
- Adaptive hint system with confidence scoring
- Multi-domain knowledge storage (gameplay, puzzles, navigation)
