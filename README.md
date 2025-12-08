
````md
# Python Environment & Dependency Management

This document covers **uv** and **pyenv**, two modern tools used for managing Python projects, dependencies, virtual environments, and Python versions.

---

## Installing uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
````

Verify installation:

```bash
uv --version
```

---

## uv Commands

`uv` is a fast Python package manager, virtual environment manager, and pip replacement.

### Command Reference

| **uv Command**                | **Explanation**                                                                                       |
| ----------------------------- | ----------------------------------------------------------------------------------------------------- |
| `uv --version`                | Show the installed version of uv.                                                                     |
| `uv init`                     | Create a new Python project with a `pyproject.toml`.                                                  |
| `uv add <package>`            | Add a dependency (similar to `poetry add`).                                                           |
| `uv add --dev <package>`      | Add a development-only dependency (e.g., pytest, black).                                              |
| `uv add -r requirements.txt`  | Add dependencies from an existing `requirements.txt` file.                                            |
| `uv remove <package>`         | Remove a dependency from the project.                                                                 |
| `uv sync`                     | Install dependencies and create/update the virtual environment (`.venv`).                             |
| `uv run <command>`            | Run a command inside the uv-managed virtual environment.                                              |
| `uv venv`                     | Create a virtual environment (`.venv` by default).                                                    |
| `uv lock`                     | Generate or update the `uv.lock` file.                                                                |
| `uv pip install <pkg>`        | Use uv’s ultra-fast pip backend to install a package (does not update `pyproject.toml` or `uv.lock`). |
| `uv python install <version>` | Install a Python version using uv.                                                                    |
| `uv python list`              | List Python versions installed by uv.                                                                 |
| `uv tool install <package>`   | Install global CLI tools (similar to `pipx install`).                                                 |
| `uv tool list`                | List globally installed tools via uv.                                                                 |
| `uv config --list`            | Show all current uv configuration settings.                                                           |

### Notes

* `uv add` updates both `pyproject.toml` and `uv.lock`.
* `uv sync` ensures your environment exactly matches the lockfile.
* Prefer `uv run` instead of manually activating virtual environments.

---

## Installing pyenv

```bash
curl -fsSL https://pyenv.run | bash
```

Add the following to `~/.zshrc` (or `~/.bashrc`):

```bash
export PYENV_ROOT="$HOME/.pyenv"
export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init -)"
```

Reload your shell:

```bash
source ~/.zshrc
```

Verify installation:

```bash
pyenv --version
```

---

## pyenv Commands

`pyenv` is used to install and manage multiple Python versions on a single system.

### Command Reference

| **pyenv Command**           | **Explanation**                                                             |
| --------------------------- | --------------------------------------------------------------------------- |
| `pyenv --version`           | Show the installed version of pyenv.                                        |
| `pyenv install --list`      | List all available Python versions you can install.                         |
| `pyenv install <version>`   | Install a specific Python version (e.g., `pyenv install 3.11.6`).           |
| `pyenv uninstall <version>` | Remove an installed Python version.                                         |
| `pyenv versions`            | List all Python versions managed by pyenv.                                  |
| `pyenv global <version>`    | Set the global (system-wide) Python version.                                |
| `pyenv local <version>`     | Set the Python version for the current project (creates `.python-version`). |
| `pyenv shell <version>`     | Set the Python version for the current shell session only.                  |
| `pyenv which <command>`     | Show the full path of the executable being used.                            |
| `pyenv rehash`              | Rebuild pyenv shims (usually automatic).                                    |
| `pyenv doctor`              | Diagnose common pyenv configuration issues (plugin required).               |
| `pyenv update`              | Update pyenv and installed plugins (plugin required).                       |

### Notes

* `pyenv` controls **which Python interpreter** is used.
* It does **not** manage dependencies or virtual environments by itself.
* Common setup:
  **pyenv** → Python version
  **uv** → Project environment & dependencies

---

## Recommended Workflow

```text
pyenv → choose Python version
uv    → create project, manage env & dependencies
```

### Example

```bash
pyenv install 3.13.7
pyenv local 3.13.7

uv init .
uv add requests
uv run python main.py
```

---

## Summary

* **pyenv**: Manages multiple Python versions cleanly.
* **uv**: Manages project dependencies, virtual environments, and fast installs.
* Used together, they provide a modern and efficient Python development workflow.

