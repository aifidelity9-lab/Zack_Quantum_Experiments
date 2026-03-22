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

## 🛠️ Modern Tech Stack & Architecture

This lab utilizes a **Client-Server / Headless Architecture**, separating computation from visualization:

- **OS**: Windows 11 with **WSL2 (Ubuntu)** for a native Linux kernel.
- **Python Engine**: Managed by **uv** (Rust-based), providing 10-100x faster dependency resolution.
- **Editor**: **VS Code Remote-WSL** for seamless coding in Linux with Windows UI.
- **Visualization**: **Jupyter Notebooks** with SVG rendering and Matplotlib for high-fidelity quantum state histograms.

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
   # Or open jupyter
   uv run jupyter notebook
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
