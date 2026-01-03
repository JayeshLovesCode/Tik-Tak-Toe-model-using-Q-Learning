# Tic-Tac-Toe Q-Learning Agent

A Python-based Reinforcement Learning project that trains an AI to play perfect Tic-Tac-Toe using the Q-Learning algorithm.

## How it Works
The agent learns by playing **1,000,000 games** against a random opponent. It stores its experience in a "Q-table" (a Python dictionary), where it tracks which moves lead to victory.

### The Bellman Equation
The core of this AI is the **Bellman Equation**. This formula allows the agent to update the value of a move based not just on the immediate reward, but on the potential for future rewards.

In the code, this is implemented as:
`q_table[state][action] += alpha * (reward + gamma * max_q - q_table[state][action])`

* **Alpha (Learning Rate):** 0.1 — How much the agent trusts new information.
* **Gamma (Discount Factor):** 0.9 — How much the agent values future moves versus immediate ones.



## The "Loser AI" Experiment
During development, I tested an **Inverse Reward** system where the goal was to train the agent to intentionally **lose**. 

**Observation:** The model did not perform perfectly in this mode. 
**Reasoning:**
1.  **Random Opponent:** During training, the opponent ('O') plays randomly. To learn how to lose effectively, the agent needs a "smart" opponent that is actually trying to win. 
2.  **Lack of Pressure:** Because 'O' plays randomly, it often fails to take the winning move even when the agent leaves it wide open. This results in accidental draws or wins, giving the agent inconsistent training data.

## Setup & Usage
1. Clone the repository.
2. Run the script:
   ```bash
   python your_file_name.py
