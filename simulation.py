import random

class Agent:
    """
    An agent that acts in the MDP environment based on a policy.
    """
    def __init__(self, mdp, policy):
        self.mdp = mdp
        self.policy = policy
        self.current_state = None
        self.total_reward = 0
        self.steps = 0
        self.path = []

    def reset(self, start_state):
        self.current_state = start_state
        self.total_reward = 0
        self.steps = 0
        self.path = [start_state]

    def step(self):
        """
        Take one step in the environment.
        Returns:
            done (bool): True if terminal state reached.
        """
        if self.mdp.is_terminal(self.current_state):
            return True

        action = self.policy[self.current_state]
        
        # Simulate transition based on probabilities
        transitions = self.mdp.get_transitions(self.current_state, action)
        
        # transitions is list of (next_state, prob, reward)
        # We need to sample one.
        
        states = [t[0] for t in transitions]
        probs = [t[1] for t in transitions]
        rewards = [t[2] for t in transitions]
        
        # Random choice
        # Note: random.choices returns a list
        index = random.choices(range(len(states)), weights=probs, k=1)[0]
        
        next_state = states[index]
        reward = rewards[index]
        
        self.current_state = next_state
        self.total_reward += reward
        self.steps += 1
        self.path.append(next_state)
        
        return self.mdp.is_terminal(next_state)

class Simulator:
    """
    Runs simulations of the agent in the environment.
    """
    def __init__(self, mdp, agent):
        self.mdp = mdp
        self.agent = agent

    def run_episode(self, start_state):
        """
        Run a single episode from start_state until terminal.
        """
        self.agent.reset(start_state)
        done = False
        while not done:
            done = self.agent.step()
            # Safety break for infinite loops if policy is bad
            if self.agent.steps > 1000:
                print("Warning: Episode exceeded 1000 steps. Terminating.")
                break
        
        return {
            "path": self.agent.path,
            "steps": self.agent.steps,
            "reward": self.agent.total_reward
        }
