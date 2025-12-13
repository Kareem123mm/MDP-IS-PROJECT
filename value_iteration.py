import numpy as np

class ValueIterationSolver:
    """
    Solves an MDP using Value Iteration.
    """
    
    def __init__(self, mdp, gamma=0.9, epsilon=1e-6):
        """
        Args:
            mdp: The MDP object.
            gamma (float): Discount factor.
            epsilon (float): Convergence threshold.
        """
        self.mdp = mdp
        self.gamma = gamma
        self.epsilon = epsilon
        self.V = {} # Value function
        self.policy = {} # Optimal policy
        self.iteration_count = 0  # Track iterations for visualization
        
        # Initialize V(s) = 0 for all states
        for s in self.mdp.get_states():
            self.V[s] = 0.0

    def run(self):
        """
        Run the Value Iteration algorithm.
        
        Returns:
            V (dict): Final value function.
            policy (dict): Optimal policy.
        """
        iteration = 0
        while True:
            delta = 0
            new_V = self.V.copy()
            
            for s in self.mdp.get_states():
                if self.mdp.is_terminal(s):
                    new_V[s] = 0.0 # Terminal state value is usually 0 or fixed reward. 
                                   # However, we modeled the reward on the transition INTO it.
                                   # So once in it, no more future rewards. V(terminal) = 0.
                    continue
                
                # Bellman Optimality Update
                # V(s) = max_a sum_{s'} P(s'|s,a) [R(s,a,s') + gamma * V(s')]
                
                action_values = []
                for a in self.mdp.get_actions():
                    q_value = 0
                    transitions = self.mdp.get_transitions(s, a)
                    
                    for (next_s, prob, reward) in transitions:
                        q_value += prob * (reward + self.gamma * self.V[next_s])
                    
                    action_values.append(q_value)
                
                best_value = max(action_values)
                new_V[s] = best_value
                
                delta = max(delta, abs(new_V[s] - self.V[s]))
            
            self.V = new_V
            iteration += 1
            
            # Check convergence
            if delta < self.epsilon:
                self.iteration_count = iteration  # Store final iteration count
                print(f"Value Iteration converged after {iteration} iterations.")
                break
        
        self._extract_policy()
        return self.V, self.policy

    def _extract_policy(self):
        """Extract the optimal policy from the computed Value Function."""
        for s in self.mdp.get_states():
            if self.mdp.is_terminal(s):
                self.policy[s] = None
                continue
            
            best_action = None
            best_q_value = float('-inf')
            
            for a in self.mdp.get_actions():
                q_value = 0
                transitions = self.mdp.get_transitions(s, a)
                
                for (next_s, prob, reward) in transitions:
                    q_value += prob * (reward + self.gamma * self.V[next_s])
                
                if q_value > best_q_value:
                    best_q_value = q_value
                    best_action = a
            
            self.policy[s] = best_action
