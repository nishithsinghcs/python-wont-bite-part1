# Chapter 1: Python Setup — Local and Online Environment

Code from *Python Won't Bite, Part 1*.

## Commands

Run these in a terminal, not in Python.

**Local Setup Guide â€” A) Windows Setup**

```bash
python --version
```

Output:

```text
Python 3.14.3
```

**Local Setup Guide â€” B) macOS Setup**

```bash
brew install python
```

**Local Setup Guide â€” B) macOS Setup**

```bash
python3 --version
```

**Local Setup Guide â€” C) Linux (Ubuntu / Debian)**

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
python3 --version
```

**Jupyter Notebook Setup â€” Option A: Install Using pip (Recommended)**

```bash
pip install notebook
```

**Jupyter Notebook Setup â€” Option A: Install Using pip (Recommended)**

```bash
jupyter notebook
```

Output:

```text
http://localhost:8888/tree
```

**Different Ways to Create a Python Environment â€” 1. Using venv (Built-in and Most Common)**

```bash
python3 -m venv myenv
```

**Different Ways to Create a Python Environment â€” 2. Using virtualenv (A More Powerful venv)**

```bash
pip install virtualenv
```

**Different Ways to Create a Python Environment â€” 2. Using virtualenv (A More Powerful venv)**

```bash
virtualenv myenv
```

**Different Ways to Create a Python Environment â€” 3. Using pyenv / pyenv-virtualenv (Manage Multiple Python Versions)**

```bash
pyenv virtualenv 3.14.3 myenv
```

**Different Ways to Create a Python Environment â€” 3. Using pyenv / pyenv-virtualenv (Manage Multiple Python Versions)**

```bash
pyenv activate myenv
```

**Different Ways to Create a Python Environment â€” 4. Using Poetry (Best for Modern Projects)**

```bash
poetry init
```

**Different Ways to Create a Python Environment â€” 4. Using Poetry (Best for Modern Projects)**

```bash
poetry install
```

**Different Ways to Create a Python Environment â€” 4. Using Poetry (Best for Modern Projects)**

```bash
eval $(poetry env activate)                    # macOS, Linux, Git Bash, WSL

Invoke-Expression (poetry env activate)        # Windows PowerShell

FOR /F "delims=" %i IN ('poetry env activate') DO %i    # Windows cmd.exe
```

**Different Ways to Create a Python Environment â€” 5. Using Conda (Data Science / ML)**

```bash
conda create -n myenv python=3.14
```

**Different Ways to Create a Python Environment â€” 5. Using Conda (Data Science / ML)**

```bash
conda activate myenv
```

## How to run

```bash
cd chapters/ch01_python_setup_local_and_online
python <file>.py
```

Solutions to this chapter's *Your Turn* exercises: [`solutions/ch01_python_setup_local_and_online`](../../solutions/ch01_python_setup_local_and_online)
