# env.py
import random

class CyberSecurityEnv:
    def __init__(self):
        self.max_steps = 10
        self.reset()

    def reset(self):
        self.state_data = {
            "password_strength": random.choice(["weak", "medium", "strong"]),
            "failed_attempts": random.randint(0, 3),
            "ip_risk": random.choice(["low", "high"]),
            "attack_type": random.choice(["none", "brute_force", "phishing"]),
            "blocked": False,
            "breach": False
        }
        self.steps = 0
        self.total_reward = 0
        return self.state()

    def state(self):
        return self.state_data

    def step(self, action):
        self.steps += 1

        reward = 0

        # 🔥 Simulate attack progression
        if self.state_data["attack_type"] == "brute_force":
            self.state_data["failed_attempts"] += 1

        if self.state_data["failed_attempts"] > 3:
            self.state_data["ip_risk"] = "high"

        # 🔥 Actions impact
        if action == "block_login":
            if self.state_data["ip_risk"] == "high":
                reward += 1.5
                self.state_data["blocked"] = True
            else:
                reward -= 0.5

        elif action == "suggest_password":
            if self.state_data["password_strength"] == "weak":
                reward += 1
                self.state_data["password_strength"] = "strong"
            else:
                reward -= 0.2

        elif action == "allow_login":
            if self.state_data["ip_risk"] == "low":
                reward += 0.5
            else:
                reward -= 1
                self.state_data["breach"] = True

        # small penalty to encourage efficiency
        reward -= 0.05

        self.total_reward += reward

        done = self.steps >= self.max_steps

        return self.state(), reward, done, {}