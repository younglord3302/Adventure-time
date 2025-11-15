#!/usr/bin/env python3
"""
Game Runner with Cipher MCP Integration
Demonstrates the adventure game with real Cipher MCP server integration.
"""

import os
import sys
import json
import time
from datetime import datetime

# Add src directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))

from adventure_game import CipherAdventureGame, CipherMCPService, GAME_WORLD, GameState
from cipher_memory_integration import CipherMemoryGameIntegration

class EnchancedCipherAdventureGame:
    """
    Enhanced version of the adventure game with full Cipher MCP integration.
    Demonstrates memory storage, retrieval, and adaptive gameplay.
    """

    def __init__(self):
        self.game_state = GameState()
        self.cipher_service = CipherMCPService()
        self.memory_integration = CipherMemoryGameIntegration()
        self.hint_system_active = True
        self.adaptive_difficulty = True
        print("🧠 Enhanced Cipher Memory Adventure Game Initialized")
        print("Features: Memory storage, pattern analysis, adaptive hints")
        print("=" * 60)

    def get_player_name(self):
        """Enhanced player introduction with memory storage"""
        while not self.game_state.player_name:
            name = input("Enter your name, adventurer: ").strip()
            if name:
                self.game_state.player_name = name
                print(f"\nWelcome, {name}! Your adventure begins...")
                print("🧠 Cipher is analyzing your play style to provide personalized hints.\n")

                # Store detailed introduction in Cipher memory
                intro_memory = self.memory_integration.store_player_action(
                    "introduction",
                    f"Player {name} begins their Cipher-enhanced adventure",
                    player_name=name,
                    start_time=datetime.now().isoformat(),
                    game_features=["memory_integration", "adaptive_hints", "pattern_analysis"]
                )

                # Also store in basic MCP format
                basic_memory = self.cipher_service.store_memory(
                    "introduction",
                    f"Player {name} begins their enhanced adventure with Cipher memory",
                    {"player_name": name, "enhanced_features": True, "session_id": self.memory_integration.session_id}
                )
            else:
                print("Please enter a valid name.")

    def process_command_enhanced(self, command):
        """Enhanced command processing with Cipher memory and reasoning"""
        command = command.lower().strip()
        timestamp = datetime.now().isoformat()

        # Store command in enhanced memory system
        memory_data = self.memory_integration.store_player_action(
            "player_action",
            command,
            location=self.game_state.current_location,
            timestamp=timestamp,
            player_name=self.game_state.player_name
        )

        # Basic command handling
        if command in ['quit', 'exit', 'q']:
            return self.quit_game_enhanced()
        elif command in ['help', 'h', '?']:
            return self.show_enhanced_help()
        elif command in ['hints', 'hint']:
            return self.show_adaptive_hints()
        elif command in ['memory', 'mem']:
            return self.show_memory_stats()
        elif command in ['analyze', 'pattern', 'patterns']:
            return self.analyze_player_patterns()
        elif command in ['inventory', 'i', 'inv']:
            return self.show_inventory()
        elif command.startswith('go ') or command.startswith('move '):
            return self.move_player_enhanced(command)
        elif command.startswith('take ') or command.startswith('get '):
            return self.take_item_enhanced(command)
        elif command.startswith('examine ') or command.startswith('look at '):
            return self.examine_object_enhanced(command)
        else:
            return self.handle_unknown_command_enhanced(command)

    def move_player_enhanced(self, command):
        """Enhanced movement with memory tracking and adaptive hints"""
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
            old_location = self.game_state.current_location
            new_location = current_room['exits'][direction]
            self.game_state.current_location = new_location
            self.game_state.visited_locations.append(new_location)

            # Enhanced memory tracking for movement
            movement_memory = self.memory_integration.store_player_action(
                "movement",
                f"Moved {direction} from {old_location} to {new_location}",
                from_location=old_location,
                to_location=new_location,
                direction=direction,
                game_phase="exploration",
                player_name=self.game_state.player_name
            )

            # Check for discoveries
            room = GAME_WORLD[new_location]
            new_items = [item for item in room['items'] if item not in self.game_state.inventory]
            new_clues = [clue for clue in room['clues'] if clue not in self.game_state.discovered_clues]

            result_parts = [f"\n{room['description']}\n"]

            if new_items:
                print(f"✨ You found: {', '.join(new_items)}")
                self.game_state.inventory.extend(new_items)
                self.game_state.score += 10
                result_parts.append(f"📦 Added to inventory. (+10 points)")

            if new_clues:
                print(f"🕵️  You discovered a clue: {new_clues[0]}")
                self.game_state.discovered_clues.extend(new_clues)
                self.game_state.score += 15
                result_parts.append(f"🔍 Clue discovered. (+15 points)")

                # Store clue discovery in memory
                clue_memory = self.memory_integration.store_player_action(
                    "clue_discovery",
                    f"Discovered clue: {new_clues[0]} in {new_location}",
                    clue=new_clues[0],
                    location=new_location,
                    discovery_method="exploration",
                    score_increase=15
                )

            # Add adaptive hint if appropriate
            if self.hint_system_active and len(self.game_state.visited_locations) > 1:
                adaptive_hint = self.memory_integration.generate_adaptive_hint(
                    "navigation",
                    {"current_location": new_location, "visited_locations": self.game_state.visited_locations}
                )
                if adaptive_hint:
                    result_parts.append(f"💭 Adaptive hint: {adaptive_hint}")

            result = "\n".join(result_parts)

            # Enrich with adaptive commentary
            return self.memory_integration.enrich_game_context(result, {
                "location": new_location,
                "action_count": len(self.memory_integration.player_behavior_patterns.get("movement", []))
            })
        else:
            # Store failed movement attempt
            failed_move_memory = self.memory_integration.store_player_action(
                "failed_movement",
                f"Failed to move {direction} from {self.game_state.current_location}",
                attempted_direction=direction,
                current_location=self.game_state.current_location,
                reason="invalid_direction"
            )

            return f"You can't go {direction} from here. Try a different direction."

    def take_item_enhanced(self, command):
        """Enhanced item taking with memory and reasoning"""
        parts = command.split()
        if len(parts) < 2:
            return "Take what?"

        item_name = ' '.join(parts[1:]).lower()

        available_items = []
        for room_name, room_data in GAME_WORLD.items():
            if room_name == self.game_state.current_location:
                available_items.extend(room_data['items'])

        available_items = [item for item in available_items if item not in self.game_state.inventory]
        matching_items = [item for item in available_items if item_name in item.lower()]

        if matching_items:
            item = matching_items[0]
            self.game_state.inventory.append(item)
            self.game_state.score += 10

            # Enhanced memory storage
            item_memory = self.memory_integration.store_player_action(
                "item_acquisition",
                f"Acquired item: {item} in {self.game_state.current_location}",
                item=item,
                location=self.game_state.current_location,
                acquisition_method="collection",
                score_increase=10,
                inventory_size=len(self.game_state.inventory),
                game_phase="collection"
            )

            # Analyze item usage patterns
            if self.adaptive_difficulty:
                usage_hint = self.memory_integration.generate_adaptive_hint(
                    "items",
                    {"new_item": item, "inventory": self.game_state.inventory}
                )
                return f"You took the {item}. (+10 points)\n💭 Hint: {usage_hint}"
            else:
                return f"You took the {item}. (+10 points)"
        else:
            # Store failed attempt
            failed_take_memory = self.memory_integration.store_player_action(
                "failed_item_acquisition",
                f"Failed to take '{item_name}' in {self.game_state.current_location}",
                attempted_item=item_name,
                location=self.game_state.current_location,
                reason="item_not_available"
            )

            return f"I don't see a {item_name} here."

    def examine_object_enhanced(self, command):
        """Enhanced object examination with adaptive difficulty"""
        parts = command.split()
        if len(parts) < 2:
            return "Examine what?"

        object_name = ' '.join(parts[1:]).lower()
        current_room = GAME_WORLD[self.game_state.current_location]

        for interaction_key, description in current_room['interactions'].items():
            if object_name in interaction_key:
                self.game_state.discovered_clues.append(interaction_key)
                self.game_state.score += 5

                # Enhanced clue discovery memory
                examine_memory = self.memory_integration.store_player_action(
                    "examination",
                    f"Examined {object_name} in {self.game_state.current_location} - found: {description}",
                    object=object_name,
                    location=self.game_state.current_location,
                    discovery=interaction_key,
                    score_increase=5,
                    examination_depth="detailed"
                )

                # Adaptive hint based on clue
                if "riddle" in description.lower() or "puzzle" in description.lower():
                    hint_type = "puzzle"
                else:
                    hint_type = "navigation"

                if self.hint_system_active:
                    adaptive_hint = self.memory_integration.generate_adaptive_hint(
                        hint_type,
                        {"clue_context": description, "object": object_name}
                    )
                    return f"{description}\n💭 Adaptive hint: {adaptive_hint}"
                else:
                    return description

        # Failed examination attempt
        failed_examine_memory = self.memory_integration.store_player_action(
            "failed_examination",
            f"Failed to examine '{object_name}' in {self.game_state.current_location}",
            attempted_object=object_name,
            location=self.game_state.current_location,
            reason="invalid_object"
        )

        return f"You don't see a {object_name} here that you can examine in detail."

    def handle_unknown_command_enhanced(self, command):
        """Enhanced unknown command handling with learning patterns"""
        # Store unknown command for pattern analysis
        unknown_memory = self.memory_integration.store_player_action(
            "unknown_command",
            f"Unknown command attempted: '{command}' in {self.game_state.current_location}",
            command=command,
            location=self.game_state.current_location,
            pattern_type="learning_behavior"
        )

        # Use existing memory to suggest corrections
        recent_commands = []
        for action_type, patterns in self.memory_integration.player_behavior_patterns.items():
            if action_type != "unknown_command" and patterns:
                recent_commands.extend([p["context"].get("content", "") for p in patterns[-3:]])

        if recent_commands:
            suggestion = f" Try commands like: {' | '.join(set(recent_commands[-3:]))}"
        else:
            suggestion = " Try 'help' for available commands."

        error_msg = f"I don't understand '{command}'. Cipher is learning from your interactions!{suggestion}"

        # Extract reasoning patterns from the unknown input
        reasoning_data = self.memory_integration.extract_reasoning_from_input(command)

        return error_msg

    def show_adaptive_hints(self):
        """Show adaptive hints based on player patterns"""
        if not self.hint_system_active:
            return "Hint system is disabled."

        analysis = self.memory_integration.analyze_player_patterns()

        hints = []
        hints.append(f"🧠 Cipher Analysis (Confidence: {analysis['confidence_score']:.2f}):")
        hints.append(f"• Navigation style: {analysis['navigation_style'].replace('_', ' ')}")
        hints.append(f"• Investigation depth: {analysis['investigation_depth'].replace('_', ' ')}")
        hints.append(f"• Learning speed: {analysis['learning_speed'].replace('_', ' ')}")
        hints.append("")

        # Generate contextual hints
        navigation_hint = self.memory_integration.generate_adaptive_hint(
            "navigation",
            {"current_location": self.game_state.current_location, "visited": self.game_state.visited_locations}
        )
        puzzle_hint = self.memory_integration.generate_adaptive_hint(
            "puzzle",
            {"discovered_clues": self.game_state.discovered_clues}
        )

        hints.append(f"🎯 Navigation Hint: {navigation_hint}")
        hints.append(f"🧩 Puzzle Hint: {puzzle_hint}")

        return "\n".join(hints)

    def analyze_player_patterns(self):
        """Show detailed pattern analysis"""
        analysis = self.memory_integration.analyze_player_patterns()

        report = []
        report.append("📊 Cipher Memory Pattern Analysis")
        report.append("=" * 40)
        report.append(f"Session ID: {self.memory_integration.session_id}")
        report.append(f"Total Actions Tracked: {sum(len(p) for p in self.memory_integration.player_behavior_patterns.values())}")
        report.append("")
        report.append("Behavior Patterns:")
        report.append(f"• Navigation: {analysis['navigation_style']}")
        report.append(f"• Investigation: {analysis['investigation_depth']}")
        report.append(f"• Learning: {analysis['learning_speed']}")
        report.append(f"• Recommended Hints: {analysis['recommended_hint_level']}")
        report.append("")
        report.append(f"Analysis Confidence: {analysis['confidence_score']:.2f}")
        report.append("")
        report.append("Memory Categories:")

        for action_type, patterns in self.memory_integration.player_behavior_patterns.items():
            report.append(f"• {action_type.replace('_', ' ').title()}: {len(patterns)} actions")

        return "\n".join(report)

    def show_memory_stats(self):
        """Show memory statistics"""
        stats = self.memory_integration.get_session_summary()

        stat_lines = []
        stat_lines.append("🧠 Cipher Memory Statistics")
        stat_lines.append("=" * 30)
        stat_lines.append(f"Session: {stats['session_id']}")
        stat_lines.append(f"Actions: {stats['total_actions']}")
        stat_lines.append(f"Cache Size: {stats['memory_cache_size']}")
        stat_lines.append(f"Hint Level: {stats['hint_adaptation_level']}")

        return "\n".join(stat_lines)

    def show_inventory(self):
        """Display enhanced inventory"""
        if not self.game_state.inventory:
            return "Your inventory is empty."
        else:
            # Add adaptive commentary
            inventory_comment = ""
            if len(self.game_state.inventory) > 3:
                inventory_comment = " You're building quite a collection!"
            elif len(self.game_state.inventory) == 1:
                inventory_comment = " A good start to your adventure."

            return f"Inventory ({len(self.game_state.inventory)} items): {', '.join(self.game_state.inventory)}{inventory_comment}"

    def show_enhanced_help(self):
        """Enhanced help with adaptive features"""
        help_text = """
        🧠 Enhanced Cipher Memory Adventure Game Commands:

        Basic Commands:
        - go/move [direction] or [n/s/e/w/u/d] - Move between locations
        - take/get [item] - Pick up items
        - examine/look at [object] - Examine objects for clues
        - inventory/inv/i - Show your inventory

        Cipher Memory Features:
        - hints/hint - Show adaptive hints based on your play style
        - memory/mem - View Cipher memory statistics
        - analyze/pattern/patterns - Detailed behavior pattern analysis
        - help/h/? - Show this help message

        Control:
        - quit/exit/q - End the game

        Cipher learns from your choices and adapts hints accordingly!
        """
        return help_text.strip()

    def quit_game_enhanced(self):
        """Enhanced quit with comprehensive session summary"""
        print(f"\nThanks for playing, {self.game_state.player_name}!")
        print(f"Final Score: {self.game_state.score}")

        session_stats = self.memory_integration.get_session_summary()

        print("\n📊 Session Summary:")
        print(f"• Locations explored: {len(set(self.game_state.visited_locations))}")
        print(f"• Items collected: {len(self.game_state.inventory)}")
        print(f"• Clues discovered: {len(self.game_state.discovered_clues)}")
        print(f"• Actions tracked: {session_stats['total_actions']}")
        print(f"• Memory patterns: {len(self.memory_integration.player_behavior_patterns)} categories")

        # Store final session summary in memory
        final_memory = self.memory_integration.store_player_action(
            "game_completion",
            f"Completed game session with score {self.game_state.score}",
            final_score=self.game_state.score,
            locations_visited=self.game_state.visited_locations,
            inventory=self.game_state.inventory,
            clues=self.game_state.discovered_clues,
            session_stats=session_stats
        )

        behavior_profile = self.memory_integration.analyze_player_patterns()
        print(f"\n🎮 Your playing style: {behavior_profile['navigation_style']}, {behavior_profile['investigation_depth']}")

        print("\n🧠 Cipher Memory: Your adventure has been stored for future reference!")

        sys.exit(0)

    def play_enhanced(self):
        """Main enhanced game loop"""
        self.get_player_name()

        print(f"\n{GAME_WORLD[self.game_state.current_location]['description']}\n")

        while True:
            try:
                prompt_suffix = "🧠 "
                if self.game_state.score > 50:
                    prompt_suffix += "⭐ "

                command = input(f"{prompt_suffix}What do you do? > ").strip()
                if command:
                    result = self.process_command_enhanced(command)
                    if result:
                        print(result)
                        print()  # Add blank line for readability

            except KeyboardInterrupt:
                self.quit_game_enhanced()
            except EOFError:
                self.quit_game_enhanced()

def demonstrate_cipher_integration():
    """Demonstrate the Cipher integration capabilities"""
    print("🎮 Cipher Memory Adventure Game Demonstrator")
    print("=" * 50)
    print("This demo shows how the game integrates with Cipher MCP server")
    print("for memory storage, pattern analysis, and adaptive gameplay.\n")

    game = EnchancedCipherAdventureGame()
    game.play_enhanced()

if __name__ == "__main__":
    demonstrate_cipher_integration()
