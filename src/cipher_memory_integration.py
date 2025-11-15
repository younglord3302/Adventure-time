#!/usr/bin/env python3
"""
Cipher Memory Integration Module
Handles all interactions with the Cipher MCP server for the adventure game.
"""

import json
import time
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional

class CipherMemoryGameIntegration:
    """
    Manages Cipher MCP server integration for the adventure game.
    Handles memory storage, retrieval, and adaptive behavior based on player patterns.
    """

    def __init__(self, session_id: str = None):
        self.session_id = session_id or f"adventure_session_{int(time.time())}"
        self.player_behavior_patterns = {}
        self.memory_cache = {}
        self.hint_level = "standard"  # adaptive: "basic", "standard", "detailed"

    def _format_memory_data(self, interaction: Dict[str, Any]) -> Dict[str, Any]:
        """Format interaction data for Cipher memory storage"""
        return {
            "interaction": json.dumps({
                "type": interaction.get("type", "game_action"),
                "content": interaction.get("content", ""),
                "context": interaction.get("context", {}),
                "timestamp": datetime.now().isoformat(),
                "session_id": self.session_id
            }),
            "knowledgeInfo": {
                "domain": "gameplay",
                "codePattern": interaction.get("pattern_type", "player_behavior")
            },
            "context": {
                "sessionId": self.session_id,
                "game_phase": interaction.get("game_phase", "exploration")
            },
            "options": {
                "similarityThreshold": 0.7,
                "maxSimilarResults": 5,
                "useLLMDecisions": True,
                "autoExtractKnowledgeInfo": True,
                "confidenceThreshold": interaction.get("confidence_level", 0.6)
            },
            "memoryMetadata": {
                "projectId": "cipher_adventure_game",
                "userId": interaction.get("player_name", "unknown_player"),
                "environment": "gaming",
                "source": "adventure_game"
            }
        }

    def store_player_action(self, action_type: str, content: str, **context) -> Dict[str, Any]:
        """Store a player action in Cipher memory for later analysis"""
        interaction_data = {
            "type": action_type,
            "content": content,
            "context": context,
            "pattern_type": self._classify_action_pattern(action_type, content),
            "game_phase": context.get("game_phase", "exploration"),
            "confidence_level": 0.8
        }

        memory_data = self._format_memory_data(interaction_data)

        # Cache locally for immediate access
        cache_key = f"{action_type}_{context.get('location', 'unknown')}_{int(time.time())}"
        self.memory_cache[cache_key] = interaction_data

        self._update_behavior_patterns(action_type, context)

        return memory_data

    def _classify_action_pattern(self, action_type: str, content: str) -> str:
        """Classify the pattern type for better memory organization"""
        if action_type == "movement":
            return "navigation_behavior"
        elif action_type == "examination":
            return "investigation_behavior"
        elif action_type == "item_acquisition":
            return "collection_behavior"
        elif action_type == "unknown_command":
            return "learning_behavior"
        elif action_type == "introduction":
            return "engagement_pattern"
        else:
            return "general_gameplay"

    def _update_behavior_patterns(self, action_type: str, context: Dict[str, Any]):
        """Track player behavior patterns for adaptive difficulty"""
        if action_type not in self.player_behavior_patterns:
            self.player_behavior_patterns[action_type] = []

        pattern_entry = {
            "timestamp": datetime.now().isoformat(),
            "context": context
        }

        self.player_behavior_patterns[action_type].append(pattern_entry)

        # Keep only recent patterns (last 20 actions per type)
        if len(self.player_behavior_patterns[action_type]) > 20:
            self.player_behavior_patterns[action_type] = self.player_behavior_patterns[action_type][-20:]

    def search_relevant_memories(self, query_type: str, **filters) -> Dict[str, Any]:
        """Search Cipher memory for relevant game information"""
        query_map = {
            "puzzle_hints": "puzzle solving patterns and clues",
            "navigation_help": "successful navigation paths",
            "item_usage": "how to use items effectively",
            "pattern_recognition": "player behavior patterns",
            "similar_situations": f"situations similar to {filters.get('current_situation', 'unknown')}"
        }

        base_query = query_map.get(query_type, "relevant gameplay information")

        search_data = {
            "query": f"{base_query} {json.dumps(filters)}",
            "top_k": 5,
            "similarity_threshold": 0.6,
            "include_metadata": True,
            "enable_query_refinement": True
        }

        return search_data

    def analyze_player_patterns(self) -> Dict[str, Any]:
        """Analyze player behavior to adapt game difficulty and hints"""
        analysis = {
            "navigation_style": self._analyze_navigation_patterns(),
            "investigation_depth": self._analyze_investigation_patterns(),
            "learning_speed": self._analyze_learning_patterns(),
            "recommended_hint_level": self._calculate_hint_level(),
            "confidence_score": 0.0
        }

        # Calculate overall confidence in analysis
        pattern_counts = sum(len(patterns) for patterns in self.player_behavior_patterns.values())
        analysis["confidence_score"] = min(1.0, pattern_counts / 50.0)  # Scale with experience

        return analysis

    def _analyze_navigation_patterns(self) -> str:
        """Analyze how the player navigates"""
        movement_patterns = self.player_behavior_patterns.get("movement", [])

        if len(movement_patterns) < 3:
            return "exploratory"

        # Check for backtracking (returning to previous locations often)
        locations = [p["context"].get("from_location") for p in movement_patterns[-10:]]
        unique_locations = len(set(locations))
        backtrack_ratio = len(locations) / max(unique_locations, 1)

        if backtrack_ratio > 2.0:
            return "methodical_exploration"
        elif backtrack_ratio < 1.2:
            return "systematic_coverage"
        else:
            return "balanced_exploration"

    def _analyze_investigation_patterns(self) -> str:
        """Analyze how thoroughly the player investigates"""
        examination_patterns = self.player_behavior_patterns.get("examination", [])

        if len(examination_patterns) < 2:
            return "surface_level"

        # Analyze time spent examining vs moving
        recent_exam = len(examination_patterns[-5:])
        recent_moves = len(self.player_behavior_patterns.get("movement", [])[-5:])

        if recent_exam > recent_moves:
            return "thorough_investigation"
        elif recent_exam == recent_moves:
            return "balanced_investigation"
        else:
            return "quick_scanning"

    def _analyze_learning_patterns(self) -> str:
        """Analyze how quickly the player learns"""
        unknown_commands = self.player_behavior_patterns.get("unknown_command", [])
        total_actions = sum(len(patterns) for patterns in self.player_behavior_patterns.values())

        if total_actions < 5:
            return "early_learning"

        error_rate = len(unknown_commands) / total_actions

        if error_rate > 0.3:
            return "slow_learning"
        elif error_rate > 0.1:
            return "moderate_learning"
        else:
            return "quick_learning"

    def _calculate_hint_level(self) -> str:
        """Determine appropriate hint level based on player patterns"""
        analysis = self.analyze_player_patterns()

        # Simple adaptive logic
        if analysis["investigation_depth"] == "surface_level" and analysis["learning_speed"] == "slow_learning":
            return "detailed"
        elif analysis["investigation_depth"] == "quick_scanning":
            return "standard"
        else:
            return "basic"

    def generate_adaptive_hint(self, clue_type: str, current_context: Dict[str, Any]) -> str:
        """Generate hints adapted to player behavior patterns"""
        hint_level = self._calculate_hint_level()

        base_hints = {
            "navigation": {
                "basic": "Try exploring different directions to find new areas.",
                "standard": "Some rooms might be hidden or require special access.",
                "detailed": "Look for patterns in room descriptions that might indicate secret passages or requirements."
            },
            "puzzle": {
                "basic": "Examine objects carefully for clues.",
                "standard": "Check for connections between items and room descriptions.",
                "detailed": "Compare similar objects across rooms for pattern recognition."
            },
            "items": {
                "basic": "Collect items you find along the way.",
                "standard": "Some items might be combined or used in specific locations.",
                "detailed": "Think about how objects might interact - some items unlock new possibilities when used together."
            }
        }

        return base_hints.get(clue_type, {}).get(hint_level, "Keep exploring!")

    def extract_reasoning_from_input(self, user_input: str) -> Dict[str, Any]:
        """Extract reasoning patterns from player input for AI analysis"""
        return {
            "userInput": user_input,
            "options": {
                "extractExplicit": True,
                "extractImplicit": True,
                "includeMetadata": True
            }
        }

    def enrich_game_context(self, base_output: str, player_context: Dict[str, Any]) -> str:
        """Enrich game response with adaptive elements based on player patterns"""
        if not self.player_behavior_patterns:
            return base_output

        # Add subtle encouragement based on player style
        analysis = self.analyze_player_patterns()

        if analysis["investigation_depth"] == "thorough_investigation":
            enhancement = " Your meticulous approach to investigation is paying off!"
        elif analysis["navigation_style"] == "methodical_exploration":
            enhancement = " Your systematic exploration style serves you well in this ancient library."
        else:
            enhancement = ""

        return base_output + enhancement

    def get_session_summary(self) -> Dict[str, Any]:
        """Get a summary of the current game session for memory storage"""
        return {
            "session_id": self.session_id,
            "start_time": datetime.now().isoformat(),  # This would be tracked separately in real implementation
            "total_actions": sum(len(patterns) for patterns in self.player_behavior_patterns.values()),
            "behavior_profile": self.analyze_player_patterns(),
            "memory_cache_size": len(self.memory_cache),
            "hint_adaptation_level": self.hint_level
        }

# Utility functions for MCP server integration
def prepare_mcp_memory_operation(operation_type: str, data: Dict[str, Any]) -> Dict[str, Any]:
    """Prepare data for MCP server tool calls"""
    if operation_type == "store_memory":
        return {
            "interaction": data.get("interaction", ""),
            "existingMemories": data.get("existing_memories", []),
            "knowledgeInfo": data.get("knowledge_info", {}),
            "context": data.get("context", {}),
            "options": data.get("options", {}),
            "memoryMetadata": data.get("memory_metadata", {})
        }
    elif operation_type == "search_memory":
        return {
            "query": data.get("query", ""),
            "top_k": data.get("top_k", 5),
            "similarity_threshold": data.get("similarity_threshold", 0.3),
            "include_metadata": data.get("include_metadata", True),
            "enable_query_refinement": data.get("enable_query_refinement", False)
        }

    return data
