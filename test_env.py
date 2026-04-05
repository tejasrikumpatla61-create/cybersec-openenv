from env import CyberSecurityEnv
from grader import grade
from q_learning import train_q_learning, get_best_action

print("Training AI agent...")
q_table = train_q_learning(episodes=500)

env = CyberSecurityEnv()
state = env.reset()

print("Initial State:", state)
print("------")

for step in range(10):
    action = get_best_action(q_table, state)

    state, reward, done, _ = env.step(action)

    print(f"Step {step+1}")
    print("Action:", action)
    print("State:", state)
    print("Reward:", reward)
    print("------")

    if done:
        break

print("Total Reward:", env.total_reward)
print("Final Score:", grade(env))