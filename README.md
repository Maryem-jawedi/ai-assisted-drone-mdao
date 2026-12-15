# AI-Assisted Drone Design Optimization

## Overview

This project demonstrates an AI-assisted Model-Based Systems Engineering (MBSE)
and Multidisciplinary Design Optimization (MDO) workflow for a simplified drone.

A Large Language Model (LLM) interprets natural-language design requirements
and invokes a Python optimization tool. GEMSEO then optimizes the battery
capacity while satisfying the requested flight endurance.

## Architecture

The project combines three main components:

1. **SysML v2:** conceptual modeling of the drone architecture,
   its properties, and endurance requirements.
2. **GEMSEO:** multidisciplinary disciplines and numerical optimization.
3. **LLM Agent (Ollama):** natural-language requirement interpretation
   and tool invocation.

The SysML v2 model and the executable GEMSEO model are complementary
representations. An automatic SysML-to-GEMSEO transformation is not
implemented in this prototype.

## Technologies

- Python 3.12
- GEMSEO 6.3.3
- NumPy
- Ollama
- Llama 3.2 (3B)
- SysML v2

## Project Structure

```text
drone-mdao/
├── drone_agent.py
├── drone_tool.py
├── drone_disciplines.py
├── drone_optimization.py
├── sellar.py
├── sellar_mda.py
├── requirements.txt
├── .gitignore
└── README.md
