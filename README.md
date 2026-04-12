# 🛡️ CyberSec-OpenEnv: AI-Based Cybersecurity Simulation Environment

## 📌 Introduction

CyberSec-OpenEnv is a reinforcement learning environment designed to simulate real-world cybersecurity scenarios.
It enables an AI agent to learn how to detect threats, respond to attacks, and protect a system from potential breaches.

This project is built using the OpenEnv framework and follows a structured RL design with tasks, graders, and reward logic.

---

## 🎯 Problem Statement

Modern systems face multiple types of cyber threats such as:

* Brute-force login attacks
* Weak password vulnerabilities
* Suspicious high-risk IP access

The objective of this environment is to train an intelligent agent that can:

* Identify risky situations
* Take appropriate defensive actions
* Minimize security breaches

---

## 🧠 Reinforcement Learning Overview

This environment follows the standard RL loop:

* **State** → Represents current system condition
* **Action** → Decision taken by the agent
* **Reward** → Feedback based on action quality
* **Goal** → Maximize cumulative reward

---

## ⚙️ Environment Design

### 🔹 State Space

The system state includes:

* `password_strength` → weak / medium / strong
* `failed_attempts` → number of login failures
* `ip_risk` → low / high
* `attack_type` → none / brute_force / phishing
* `blocked` → whether attacker is blocked
* `breach` → whether system is compromised

---

### 🔹 Action Space

The agent can perform:

* `allow_login` → allow user access
* `block_login` → block suspicious activity
* `suggest_password` → improve weak password

---

## 🏆 Tasks & Difficulty Levels

The environment includes progressive difficulty:

### 🟢 Easy

Improve weak passwords to strengthen system security

### 🟡 Medium

Handle repeated failed login attempts and reduce risk

### 🔴 Hard

Prevent attacks and avoid system breaches

---

## 🎯 Reward Mechanism

The reward system is designed to guide intelligent behavior:

* ✅ Positive reward for correct defensive actions
* ⚠️ Negative reward for risky or incorrect decisions
* ⏱ Small penalty per step to encourage efficiency

---

## 📊 Evaluation (Grading System)

The agent is evaluated using a score between **0.0 and 1.0**, based on:

* Password strength improvement
* Reduction in system risk
* Successful attack mitigation
* Avoidance of security breaches

---

## 📁 Project Structure

```
cybersec-openenv/
│── env.py              # Environment logic
│── tasks.py            # Task definitions
│── grader.py           # Evaluation logic
│── q_learning.py       # RL training implementation
│── test_env.py         # Simulation runner
│── ui_app.py           # Interactive demo
│── openenv.yaml        # OpenEnv configuration
│── README.md           # Project documentation
```

---

## ▶️ How to Run Locally

### 1. Install dependencies

```bash
pip install openenv-core
```

### 2. Run environment

```bash
uv run server
```

### 3. Test simulation

```bash
python test_env.py
```

---

## 🚀 Deployment (Hugging Face Spaces)

```bash
huggingface-cli login
openenv push --repo-id your-username/cybersec-openenv
```

---

## 💡 Key Highlights

* Real-world cybersecurity simulation
* Reinforcement learning based decision system
* Structured tasks with increasing difficulty
* Automated grading and evaluation
* OpenEnv compliant design

---

## 🔮 Future Improvements

* Add phishing-specific attack simulation
* Introduce multi-agent defense system
* Integrate real-world log datasets
* Visual dashboard with attack analytics

---

## 👨‍💻 Author

Developed as part of OpenEnv Hackathon submission.
