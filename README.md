# ⚛️ Zack's Quantum Lab: Exploring Entanglement

[![Framework: Cirq](https://img.shields.io/badge/Framework-Google%20Cirq-blue.svg)](https://quantumai.google/cirq)
[![Environment: WSL2](https://img.shields.io/badge/Env-WSL2-orange.svg)](https://learn.microsoft.com/en-us/windows/wsl/)
[![Package Manager: uv](https://img.shields.io/badge/Manager-uv-green.svg)](https://astral.sh/uv/)

Welcome to my personal **Quantum Computing Laboratory**. This project explores the boundary between classical logic and quantum mechanics using **Google Cirq** and a modern, high-performance development stack.

---

## 🔬 Core Experiment: The Bell State (Quantum Entanglement)

In this lab, we successfully demonstrated the **Bell State (|Φ+⟩)**, a phenomenon Einstein famously called "spooky action at a distance."

### 1. Quantum Circuit Design
The circuit uses a **Hadamard (H) Gate** to create superposition and a **Controlled-NOT (CNOT) Gate** to entangle two qubits.

```text
0: ───H───@───M('result')───
          │   │
1: ───────X───M─────────────
```

### 2. Experimental Proof
Our simulation results show a strong correlation between two entangled qubits:
- **State 00**: ~50% probability
- **State 11**: ~50% probability
- **State 01/10**: **0% probability** (The proof of entanglement!)

---

## 🛠️ Remote Lab Connectivity & Workflows

To achieve a professional, isolated development environment, we use a **Client-Server / Headless Architecture**.

### 1. VS Code Remote-WSL (The IDE Bridge)
This allows you to use Windows VS Code to edit files and run code directly inside the Linux kernel:
1.  **Install**: Extension `Remote - WSL`.
2.  **Connect**: Click the **`><`** icon in the bottom-left corner of VS Code.
3.  **Command**: Select **"Connect to WSL"**.
4.  **Result**: Your terminal and environment are now natively Linux-based.

### 2. Jupyter Headless Workflow (Client-Server Mode)
Run heavy quantum simulations in WSL and visualize them in your favorite Windows browser:
1.  **Start Server (WSL)**: 
    ```bash
    uv run jupyter notebook --no-browser
    ```
2.  **Handshake**: Copy the URL with the `token=...` from the WSL terminal.
3.  **Visualize (Windows)**: Paste the URL into **Chrome/Edge** on Windows.
4.  **Localhost Forwarding**: WSL2 automatically tunnels the **8888** port to your Windows host.

---

## 🏃 Quick Start: Restore the Lab

If you have **uv** installed, you can replicate this environment in seconds:

1. **Clone the Repo**:
   ```bash
   git clone https://github.com/aifidelity9-lab/Zack_Quantum_Experiments.git
   cd Zack_Quantum_Experiments
   ```

2. **Sync Environment**:
   ```bash
   uv sync
   ```

3. **Run Experiment**:
   ```bash
   uv run python app/experiment1.py
   # Or open jupyter via VS Code / Browser
   ```

---

## 🎓 Physics Deep Dive: Why Superconducting Qubits?

Unlike classical **CMOS gates** (Deterministic/Irreversible), these experiments are designed for **Superconducting Qubits** (Transmon):
- **LC Oscillators**: We use **Josephson Junctions** as non-linear inductors to lock the energy levels into a binary |0> and |1> system.
- **Microwave Control**: The gates are implemented via precise **5.0 GHz microwave pulses**.
- **Cryogenic Environment**: Operates at **-273°C** (20mK) to block thermal noise.

---

## 🚀 Future Roadmap
- [ ] Implement 3-qubit **GHZ State** entanglement.
- [ ] Simulate **Quantum Noise** (Depolarizing/Phase flip).
- [ ] Explore **Deutsch-Jozsa Algorithm**.

---
*Created with ❤️ by ZackLiang and Gemini CLI Assistant.*
