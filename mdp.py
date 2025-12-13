"""
4x4 Grid World MDP - Enhanced Realistic Environment
===================================================
Professional grid-based navigation with obstacles and rewards.
"""

import numpy as np


class HallwayMDP:
    """
    Markov Decision Process for Robot Navigation in a 4x4 Grid World.
    
    States:
        16 states in a 4x4 grid (0-15)
        State numbering: row * 4 + col
        
    Actions:
        'UP', 'DOWN', 'LEFT', 'RIGHT'
        
    Dynamics:
        - Action succeeds with probability success_prob (default 0.8)
        - Stays in place with probability (1 - success_prob)
        - Grid boundaries and obstacles block movement
        
    Rewards:
        - +100 for reaching goal state (15 - bottom right)
        - -1 per step otherwise
        - -10 for hitting obstacles
        
    Grid Layout (4x4):
        [ 0][ 1][ 2][ 3]
        [ 4][XX][XX][ 7]
        [ 8][XX][XX][11]
        [12][13][14][GOAL]
        
    Obstacles (XX): States 5, 6, 9, 10 (center 2x2 block)
    Start: State 0 (top-left)
    Goal: State 15 (bottom-right)
    """
    
    def __init__(self, success_prob=0.8, grid_size=4):
        """
        Initialize the 4x4 Grid MDP.
        
        Args:
            success_prob: Probability that action succeeds (default 0.8)
            grid_size: Size of grid (default 4x4)
        """
        self.grid_size = grid_size
        self.n_states = grid_size * grid_size
        self.states = list(range(self.n_states))
        self.actions = ['UP', 'DOWN', 'LEFT', 'RIGHT']
        self.terminal_state = self.n_states - 1  # Bottom-right corner (15)
        self.obstacles = [5, 6, 9, 10]  # Center 2x2 block
        self.step_cost = -1.0
        self.goal_reward = 100.0
        self.obstacle_penalty = -10.0
        self.success_prob = success_prob
        self.fail_prob = 1.0 - success_prob
    
    def state_to_grid(self, state):
        """Convert state number to (row, col) coordinates."""
        row = state // self.grid_size
        col = state % self.grid_size
        return row, col
    
    def grid_to_state(self, row, col):
        """Convert (row, col) coordinates to state number."""
        if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
            return row * self.grid_size + col
        return None
    
    def is_obstacle(self, state):
        """Check if state is an obstacle."""
        return state in self.obstacles
    
    def get_states(self):
        """Return list of all states."""
        return self.states
    
    def get_actions(self):
        """Return list of all possible actions."""
        return self.actions
    
    def is_terminal(self, state):
        """Check if a state is terminal."""
        return state == self.terminal_state
    
    def get_transitions(self, state, action):
        """
        Get transitions for a given state and action.
        
        Args:
            state (int): Current state
            action (str): Action taken ('UP', 'DOWN', 'LEFT', 'RIGHT')
            
        Returns:
            list of tuples: (next_state, probability, reward)
        """
        if self.is_terminal(state) or self.is_obstacle(state):
            return []
        
        transitions = []
        row, col = self.state_to_grid(state)
        
        # Determine target state based on action
        if action == 'UP':
            target_row, target_col = row - 1, col
        elif action == 'DOWN':
            target_row, target_col = row + 1, col
        elif action == 'LEFT':
            target_row, target_col = row, col - 1
        elif action == 'RIGHT':
            target_row, target_col = row, col + 1
        else:
            raise ValueError(f"Invalid action: {action}")
        
        # Check if target is valid
        target_state = self.grid_to_state(target_row, target_col)
        
        # Success outcome (intended move)
        if target_state is None or self.is_obstacle(target_state):
            # Hit boundary or obstacle - stay in place
            success_state = state
        else:
            success_state = target_state
        
        # Fail outcome (stay in place due to noise)
        fail_state = state
        
        # Combine probabilities
        outcomes = {}
        outcomes[success_state] = outcomes.get(success_state, 0.0) + self.success_prob
        outcomes[fail_state] = outcomes.get(fail_state, 0.0) + self.fail_prob
        
        # Generate transitions with rewards
        for next_state, prob in outcomes.items():
            if next_state == self.terminal_state:
                reward = self.goal_reward
            elif self.is_obstacle(next_state):
                reward = self.obstacle_penalty
            else:
                reward = self.step_cost
            
            transitions.append((next_state, prob, reward))
        
        return transitions
    
    def render_grid(self):
        """Render the grid as ASCII art."""
        print("\nGrid World (4x4):")
        print("─" * 25)
        for row in range(self.grid_size):
            line = ""
            for col in range(self.grid_size):
                state = self.grid_to_state(row, col)
                if state == self.terminal_state:
                    line += "[GOAL]"
                elif self.is_obstacle(state):
                    line += "[ XX ]"
                else:
                    line += f"[{state:^4d}]"
            print(line)
        print("─" * 25)
        print(f"Obstacles: {self.obstacles}")
        print(f"Goal: State {self.terminal_state}")
        print()
