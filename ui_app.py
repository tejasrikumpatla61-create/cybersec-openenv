from env import CyberSecurityEnv
from q_learning import train_q_learning, get_best_action

env = CyberSecurityEnv()
q_table = train_q_learning(episodes=300)

state = env.reset()

print("\n=== CYBERSECURITY AI DASHBOARD ===\n")

for step in range(10):
    print(f"\nStep {step+1}")
    print("Current State:", state)

    action = get_best_action(q_table, state)
    print("AI Action:", action)

    state, reward, done, _ = env.step(action)

    print("Reward:", reward)

    if done:
        break

print("\nFinal Total Reward:", env.total_reward)