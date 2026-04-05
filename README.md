<<<<<<< HEAD
# 🛡️ AI-Powered Cybersecurity Environment (OpenEnv)

## 🚀 Overview
This project simulates a real-world cybersecurity system using a Reinforcement Learning (RL) environment.

An AI agent learns to make intelligent decisions such as:
- Allowing login
- Blocking suspicious users
- Strengthening weak passwords

---

## 🎯 Problem Statement
Modern systems face:
- Brute-force attacks
- Phishing attempts
- Weak password vulnerabilities

This project models these challenges and trains an AI agent to respond optimally.

---

## 🧠 Environment Design

### 🔹 State Space
- `password_strength`: weak / medium / strong
- `failed_attempts`: number of login failures
- `ip_risk`: low / high
- `attack_type`: none / brute_force / phishing

---

### 🔹 Action Space
- `allow_login`
- `block_login`
- `suggest_password`

---

### 🔹 Reward System
- +1 → Correct security decision
- +0.5 → Safe low-risk allowance
- +0.7 → Strengthening weak passwords
- -0.5 → Incorrect or risky action

---

## 🤖 Reinforcement Learning

We implemented **Q-Learning**, where the agent:
- Explores different actions
- Learns from rewards
- Improves decision-making over time

---

## ⚙️ Project Structure
- env.py → Environment logic
- q_learning.py → RL training
- agent.py → Decision policy
- grader.py → Evaluation
- test_env.py → Simulation runner
- ui_app.py → Dashboard view
---

## ▶️ How to Run

### 1. Install dependencies
=======
---
title: Cybersec Openenv
emoji: 🏆
colorFrom: pink
colorTo: green
sdk: gradio
sdk_version: 6.11.0
app_file: app.py
pinned: false
---

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference
>>>>>>> bc641891c2adffd302a056bc86f356e329d84177
