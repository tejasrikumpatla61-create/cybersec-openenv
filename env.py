# env.py
import random

class CyberSecurityEnv:
    def __init__(self):
        self.reset()

    def reset(self):
        self.state_data = {
            "password_strength": random.choice(["weak", "medium", "strong"]),
            "failed_attempts": random.randint(0, 5),
            "ip_risk": random.choice(["low", "high"]),
            "attack_type": random.choice(["none", "brute_force", "phishing"])  # ✅ FIX
        }
        self.steps = 0
        self.total_reward = 0
        return self.state()

    def state(self):
        return self.state_data

    def step(self, action):
        self.steps += 1

        # 🔥 Simulate attack behavior
        if self.state_data["attack_type"] == "brute_force":
            self.state_data["failed_attempts"] += 2

        if self.state_data["failed_attempts"] > 3:
            self.state_data["ip_risk"] = "high"

        reward = self.calculate_reward(action)

        # Apply action effects
        if action == "suggest_password":
            self.state_data["password_strength"] = "strong"

        self.state_data["failed_attempts"] += 1
        self.total_reward += reward

        done = self.steps >= 10

        return self.state(), reward, done, {}

    def calculate_reward(self, action):
        reward = 0

        if self.state_data["ip_risk"] == "high" and action == "block_login":
            reward += 1

        elif self.state_data["password_strength"] == "weak" and action == "suggest_password":
            reward += 0.7

        elif action == "allow_login" and self.state_data["ip_risk"] == "low":
            reward += 0.5

        else:
            reward -= 0.5

        return reward