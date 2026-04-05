import random
from env import CyberSecurityEnv

actions = ["allow_login", "block_login", "suggest_password"]

def state_to_key(state):
    return (
        state["password_strength"],
        state["ip_risk"],
        state["attack_type"]
    )

def train_q_learning(episodes=1000):
    env = CyberSecurityEnv()
    q_table = {}

    alpha = 0.1      # learning rate
    gamma = 0.9      # discount
    epsilon = 0.2    # exploration

    for episode in range(episodes):
        state = env.reset()
        state_key = state_to_key(state)

        for _ in range(10):

            # Initialize Q-values
            if state_key not in q_table:
                q_table[state_key] = {a: 0 for a in actions}

            # Exploration vs exploitation
            if random.random() < epsilon:
                action = random.choice(actions)
            else:
                action = max(q_table[state_key], key=q_table[state_key].get)

            next_state, reward, done, _ = env.step(action)
            next_key = state_to_key(next_state)

            if next_key not in q_table:
                q_table[next_key] = {a: 0 for a in actions}

            # Q-learning update
            best_next = max(q_table[next_key].values())

            q_table[state_key][action] += alpha * (
                reward + gamma * best_next - q_table[state_key][action]
            )

            state_key = next_key

            if done:
                break

    return q_table


def get_best_action(q_table, state):
    key = state_to_key(state)
    if key not in q_table:
        return random.choice(actions)
    return max(q_table[key], key=q_table[key].get)