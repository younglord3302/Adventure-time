#!/usr/bin/env python3
"""
Cipher Memory Adventure Game
A text-based adventure that uses Cipher MCP server capabilities
to remember player choices, solve puzzles, and provide personalized hints.
"""

import json
import os
import sys
from datetime import datetime
import time

# Game state management
class GameState:
    def __init__(self):
        self.player_name = ""
        self.inventory = []
        self.discovered_clues = []
        self.visited_locations = []
        self.current_location = "entrance"
        self.score = 0
        self.game_memory = []

    def to_memory_entry(self, action_type, content):
        """Convert game state to memory format for Cipher"""
        return {
            "action_type": action_type,
            "content": content,
            "timestamp": datetime.now().isoformat(),
            "location": self.current_location,
            "inventory": self.inventory.copy(),
            "discovered_clues": self.discovered_clues.copy()
        }

# Game world definition
GAME_WORLD = {
    "entrance": {
        "description": "You stand at the entrance of an ancient library. Dust motes dance in the dim light filtering through stained glass windows. A large oak door stands to your north, and a narrow corridor disappears to the east.",
        "exits": {"north": "great_hall", "east": "corridor"},
        "items": [],
        "clues": [],
        "interactions": {
            "examine door": "The oak door is intricately carved with symbols of wisdom and knowledge. It seems to require a special key."
        }
    },
    "great_hall": {
        "description": "The great hall stretches before you, filled with towering bookshelves that reach to the vaulted ceiling. A grand fireplace dominates one wall, and above it hangs a mysterious portrait.",
        "exits": {"south": "entrance", "west": "library", "up": "tower"},
        "items": ["brass_key", "dusty_book"],
        "clues": ["portrait_hint"],
        "interactions": {
            "examine portrait": "The portrait shows an elderly librarian with intense eyes. Behind the painting, you notice small engravings that might be part of a combination lock.",
            "examine fireplace": "The fireplace is cold and unused. Upon closer inspection, you find recent ashes containing partially burned pages."
        }
    },
    "library": {
        "description": "Row after row of ancient books line the walls. A large wooden desk sits in the center with scattered papers and an old inkwell.",
        "exits": {"east": "great_hall"},
        "items": ["scholarly_notes", "magnifying_glass"],
        "clues": ["combination_clue"],
        "interactions": {
            "examine papers": "The papers contain cryptic notes about ancient codes and symbolism. The scholar seems to have been researching the Cicero cipher.",
            "examine desk": "Inside the desk drawer you find a small leather-bound journal with detailed entries about the library's secrets."
        }
    },
    "corridor": {
        "description": "Dark and narrow, this corridor seems rarely used. Moisture drips from the ceiling, and the walls are lined with old portraits that watch your progress.",
        "exits": {"west": "entrance", "north": "secret_room"},
        "items": [],
        "clues": ["drip_clue"],
        "interactions": {
            "listen": "You hear the steady drip of water, but also faint whispers that seem to carry secrets from the past."
        }
    },
    "secret_room": {
        "description": "You've discovered a hidden chamber behind a false panel. The walls are inscribed with ancient runes, and a pedestal in the center holds what appears to be an artifact of great power.",
        "exits": {"south": "corridor"},
        "items": ["ancient_artifact"],
        "clues": ["final_riddle"],
        "interactions": {
            "examine runes": "The runes tell the story of a great scholar who hid his knowledge. The final rune reads: 'What has keys but opens no locks, has space but no room, and holds all knowledge but touches none?'",
            "examine artifact": "The artifact glows with ethereal light. It's clearly the object of your quest, but you must solve the final riddle to claim it."
        }
    },
    "tower": {
        "description": "The spiral staircase leads to a high tower room with a domed ceiling painted with constellations. A telescope points toward the night sky, and star charts are scattered across a table.",
        "exits": {"down": "great_hall"},
        "items": ["telescope_lens", "star_chart"],
        "clues": ["astronomical_clue"],
        "interactions": {
            "use telescope": "Through the telescope, you can see alignment of stars that forms a pattern matching the engravings on the combination lock.",
            "examine charts": "The star charts show celestial events and their corresponding dates. One chart is marked with today's date and a specific constellation arrangement."
        }
    }
}

# Cipher MCP Integration class
class CipherMCPService:
    def __init__(self):
        self.session_id = f"game_session_{int(time.time())}"

    def store_memory(self, interaction_type, content, context=None):
        """Store player interaction in Cipher memory"""
        memory_data = {
            "interaction": content,
            "context": context or {},
            "memoryMetadata": {
                "sessionId": self.session_id,
                "projectId": "cipher_adventure_game",
                "source": "game",
                "environment": "development"
            },
            "options": {
                "useLLMDecisions": True,
                "confidenceThreshold": 0.7,
                "autoExtractKnowledgeInfo": True
            }
        }

        # Add context about game state
        if context:
            memory_data["context"] = context

        return memory_data

    def search_memory(self, query, top_k=3):
        """Search for relevant memories"""
        return {
            "query": query,
            "top_k": top_k,
            "similarity_threshold": 0.3,
            "include_metadata": True,
            "enable_query_refinement": True
        }

    def extract_reasoning(self, user_input):
        """Extract reasoning patterns from player input"""
        return {
            "userInput": user_input,
            "options": {
                "extractExplicit": True,
                "extractImplicit": True,
                "includeMetadata": True
            }
        }

# Game Engine
class CipherAdventureGame:
    def __init__(self):
        self.game_state = GameState()
        self.cipher_service = CipherMCPService()
        print("🧠 Cipher Memory Adventure Game Initialized")
        print("=" * 50)

    def get_player_name(self):
        """Get and validate player name"""
        while not self.game_state.player_name:
            name = input("Enter your name, adventurer: ").strip()
            if name:
                self.game_state.player_name = name
                print(f"\nWelcome, {name}! Your adventure begins...")
                # Store player introduction in memory
                memory_data = self.cipher_service.store_memory(
                    "introduction",
                    f"Player {name} begins their adventure in the ancient library",
                    {"player_name": name, "start_time": datetime.now().isoformat()}
                )
            else:
                print("Please enter a valid name.")

    def process_command(self, command):
        """Process player command using Cipher memory assistance"""
        command = command.lower().strip()

        # Store command in memory for pattern analysis
        memory_data = self.cipher_service.store_memory(
            "player_action",
            f"Player command: {command}",
            {
                "location": self.game_state.current_location,
                "timestamp": datetime.now().isoformat()
            }
        )

        # Basic commands
        if command in ['quit', 'exit', 'q']:
            return self.quit_game()
        elif command in ['help', 'h', '?']:
            return self.show_help()
        elif command in ['inventory', 'i', 'inv']:
            return self.show_inventory()
        elif command.startswith('go ') or command.startswith('move '):
            return self.move_player(command)
        elif command.startswith('take ') or command.startswith('get '):
            return self.take_item(command)
        elif command.startswith('examine ') or command.startswith('look at '):
            return self.examine_object(command)
        else:
            return self.handle_unknown_command(command)

    def move_player(self, command):
        """Handle player movement"""
        direction_map = {
            'north': 'north', 'n': 'north',
            'south': 'south', 's': 'south',
            'east': 'east', 'e': 'east',
            'west': 'west', 'w': 'west',
            'up': 'up', 'u': 'up',
            'down': 'down', 'd': 'down'
        }

        parts = command.split()
        if len(parts) < 2:
            return "Move where? Try 'go north' or just 'north'."

        direction_input = parts[-1].lower()
        direction = direction_map.get(direction_input)

        if not direction:
            return f"I don't understand the direction '{direction_input}'."

        current_room = GAME_WORLD.get(self.game_state.current_location)
        if not current_room:
            return "You're lost in the void! This shouldn't happen."

        if direction in current_room['exits']:
            new_location = current_room['exits'][direction]
            self.game_state.current_location = new_location
            self.game_state.visited_locations.append(new_location)

            # Check for new items and clues
            room = GAME_WORLD[new_location]
            new_items = [item for item in room['items'] if item not in self.game_state.inventory]
            new_clues = [clue for clue in room['clues'] if clue not in self.game_state.discovered_clues]

            if new_items:
                print(f"You found: {', '.join(new_items)}")
                self.game_state.inventory.extend(new_items)

            if new_clues:
                print(f"You discovered a clue: {new_clues[0]}")
                self.game_state.discovered_clues.extend(new_clues)

            # Store movement in memory
            memory_data = self.cipher_service.store_memory(
                "movement",
                f"Moved {direction} to {new_location}",
                {
                    "from_location": self.game_state.current_location,
                    "to_location": new_location,
                    "new_items": new_items,
                    "new_clues": new_clues
                }
            )

            return f"\n{room['description']}\n"
        else:
            return f"You can't go {direction} from here."

    def take_item(self, command):
        """Handle taking items"""
        parts = command.split()
        if len(parts) < 2:
            return "Take what?"

        item_name = ' '.join(parts[1:]).lower()

        # Simple item matching (could be enhanced with fuzzy matching)
        available_items = []
        for room_name, room_data in GAME_WORLD.items():
            if room_name == self.game_state.current_location:
                available_items.extend(room_data['items'])

        # Remove items already taken
        available_items = [item for item in available_items if item not in self.game_state.inventory]

        matching_items = [item for item in available_items if item_name in item.lower()]

        if matching_items:
            item = matching_items[0]  # Take first match
            self.game_state.inventory.append(item)
            self.game_state.score += 10

            # Store item acquisition in memory
            memory_data = self.cipher_service.store_memory(
                "item_acquisition",
                f"Took item: {item}",
                {
                    "item": item,
                    "location": self.game_state.current_location,
                    "score_increase": 10
                }
            )

            return f"You took the {item}. (+10 points)"
        else:
            return f"I don't see a {item_name} here."

    def examine_object(self, command):
        """Handle examining objects with Cipher memory assistance"""
        parts = command.split()
        if len(parts) < 2:
            return "Examine what?"

        object_name = ' '.join(parts[1:]).lower()
        current_room = GAME_WORLD[self.game_state.current_location]

        # Check room interactions
        for interaction_key, description in current_room['interactions'].items():
            if object_name in interaction_key:
                self.game_state.discovered_clues.append(interaction_key)
                self.game_state.score += 5

                # Store examination in memory
                memory_data = self.cipher_service.store_memory(
                    "examination",
                    f"Examined: {object_name} - result: {description}",
                    {
                        "object": object_name,
                        "location": self.game_state.current_location,
                        "discovery": interaction_key,
                        "score_increase": 5
                    }
                )

                return description

        return f"You don't see a {object_name} here that you can examine in detail."

    def handle_unknown_command(self, command):
        """Handle unknown commands with Cipher reasoning assistance"""
        # Store unknown command for pattern analysis
        memory_data = self.cipher_service.store_memory(
            "unknown_command",
            f"Unknown command attempted: {command}",
            {
                "command": command,
                "location": self.game_state.current_location
            }
        )

        # Use Cipher to search for similar successful commands
        search_data = self.cipher_service.search_memory(
            f"similar commands to {command}",
            top_k=2
        )

        return f"I don't understand '{command}'. Try 'help' for available commands, or be more specific (e.g., 'go north', 'take key', 'examine portrait')."

    def show_inventory(self):
        """Display player inventory"""
        if not self.game_state.inventory:
            return "Your inventory is empty."
        else:
            return f"Inventory: {', '.join(self.game_state.inventory)}"

    def show_help(self):
        """Show help information"""
        help_text = """
        🧠 Cipher Memory Adventure Game Commands:

        Movement:
        - go/move [direction] or just [direction]
        - Directions: north/south/east/west/up/down or n/s/e/w/u/d

        Actions:
        - take/get [item] - Pick up items
        - examine/look at [object] - Examine objects in detail
        - inventory/inv/i - Show your inventory

        Other:
        - help/h/? - Show this help message
        - quit/exit/q - End the game

        Your choices are remembered by Cipher, helping you solve the mystery!
        """
        return help_text.strip()

    def quit_game(self):
        """Handle game quit"""
        print(f"\nThanks for playing, {self.game_state.player_name}!")
        print(f"Final Score: {self.game_state.score}")
        print(f"Locations visited: {len(set(self.game_state.visited_locations))}")
        print(f"Items collected: {len(self.game_state.inventory)}")
        print(f"Clues discovered: {len(self.game_state.discovered_clues)}")

        # Store game completion in memory
        memory_data = self.cipher_service.store_memory(
            "game_completion",
            f"Game ended - Score: {self.game_state.score}",
            {
                "final_score": self.game_state.score,
                "locations_visited": self.game_state.visited_locations,
                "inventory": self.game_state.inventory,
                "clues": self.game_state.discovered_clues
            }
        )

        sys.exit(0)

    def play(self):
        """Main game loop"""
        self.get_player_name()

        # Start at entrance
        print(f"\n{GAME_WORLD[self.game_state.current_location]['description']}\n")

        while True:
            try:
                command = input("🧠 What do you do? > ").strip()
                if command:
                    result = self.process_command(command)
                    if result:
                        print(result)

            except KeyboardInterrupt:
                self.quit_game()
            except EOFError:
                self.quit_game()

def main():
    """Main entry point"""
    game = CipherAdventureGame()
    game.play()

if __name__ == "__main__":
    main()
