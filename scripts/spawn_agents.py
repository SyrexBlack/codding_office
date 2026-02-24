#!/usr/bin/env python3
"""
Office Manager Helper Script

Автоматизирует создание worktrees и запуск агентов через OpenClaw API.
"""

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List


def create_state_dir(workspace: Path) -> Path:
    """Создает директорию для state files"""
    state_dir = workspace / "coding-office-state"
    state_dir.mkdir(exist_ok=True)
    return state_dir


def create_worktree(repo_path: Path, agent_name: str, base_branch: str = "main") -> Path:
    """Создает git worktree для агента"""
    worktree_path = Path(f"/tmp/coding-office-{agent_name}")
    
    # Удалить старый worktree если существует
    if worktree_path.exists():
        subprocess.run(
            ["git", "worktree", "remove", "--force", str(worktree_path)],
            cwd=repo_path,
            capture_output=True
        )
    
    # Создать новый worktree
    branch_name = f"coding-office/{agent_name}"
    subprocess.run(
        ["git", "worktree", "add", "-b", branch_name, str(worktree_path), base_branch],
        cwd=repo_path,
        check=True,
        capture_output=True
    )
    
    return worktree_path


def init_agent_status(state_dir: Path, agent_name: str, task: str):
    """Инициализирует статус-файл для агента"""
    status_file = state_dir / f"{agent_name}-status.json"
    status = {
        "agent": agent_name,
        "status": "initialized",
        "progress": 0,
        "current_task": task,
        "completed": [],
        "blockers": [],
        "files_changed": [],
        "tests_passing": None,
        "last_update": None
    }
    
    with open(status_file, "w") as f:
        json.dump(status, f, indent=2)


def generate_spawn_command(agent_name: str, worktree_path: Path, task: str, timeout: int = 1800) -> Dict:
    """Генерирует команду для sessions_spawn"""
    agent_roles = {
        "backend-dev": "Backend Developer. Focus on API, database, server logic.",
        "frontend-dev": "Frontend Developer. Focus on UI components, styling, user experience.",
        "devops": "DevOps Engineer. Focus on Docker, CI/CD, deployment, infrastructure.",
        "qa": "QA Engineer. Focus on writing tests, finding bugs, quality assurance.",
        "docs": "Documentation Writer. Focus on README, API docs, code comments."
    }
    
    role = agent_roles.get(agent_name, "Developer")
    
    return {
        "label": agent_name,
        "task": f"""You are {role}

Work directory: {worktree_path}

Your task: {task}

Important:
1. Work ONLY in {worktree_path}
2. Update status file: workspace/coding-office-state/{agent_name}-status.json every 10-15 min
3. Make atomic commits with prefix [{agent_name}]
4. When done, run: openclaw system event --text "✅ {agent_name} completed: [brief summary]" --mode now

Status file format:
{{
  "status": "in_progress" | "completed" | "blocked",
  "progress": 0-100,
  "current_task": "what you're doing now",
  "completed": ["list", "of", "done", "items"],
  "blockers": ["any", "blocking", "issues"],
  "files_changed": ["list", "of", "modified", "files"],
  "tests_passing": true/false/null,
  "last_update": "ISO timestamp"
}}

Start working!""",
        "runTimeoutSeconds": timeout
    }


def main():
    if len(sys.argv) < 3:
        print("Usage: spawn_agents.py <project_path> <task_description>")
        sys.exit(1)
    
    project_path = Path(sys.argv[1]).resolve()
    task_description = " ".join(sys.argv[2:])
    
    if not project_path.exists():
        print(f"Error: Project path {project_path} does not exist")
        sys.exit(1)
    
    workspace = Path.home() / ".openclaw" / "workspace"
    state_dir = create_state_dir(workspace)
    
    agents = [
        ("backend-dev", "Implement backend API and database"),
        ("frontend-dev", "Build UI components and frontend"),
        ("devops", "Setup Docker, CI/CD, and deployment"),
        ("qa", "Write tests and verify quality"),
        ("docs", "Write documentation and API specs")
    ]
    
    print(f"🏢 Initializing Coding Office for: {task_description}\n")
    
    spawn_commands = []
    
    for agent_name, default_task in agents:
        print(f"📋 Setting up {agent_name}...")
        
        # Создать worktree
        worktree_path = create_worktree(project_path, agent_name)
        print(f"   ✅ Worktree: {worktree_path}")
        
        # Инициализировать статус
        init_agent_status(state_dir, agent_name, f"{default_task} - {task_description}")
        print(f"   ✅ Status file: {state_dir}/{agent_name}-status.json")
        
        # Сгенерировать команду spawn
        spawn_cmd = generate_spawn_command(agent_name, worktree_path, f"{default_task} - {task_description}")
        spawn_commands.append(spawn_cmd)
        print()
    
    print("🚀 Ready to spawn agents!")
    print("\nRun these commands in OpenClaw:\n")
    
    for cmd in spawn_commands:
        print(f"sessions_spawn(")
        print(f'  label: "{cmd["label"]}",')
        print(f'  task: """{cmd["task"]}""",')
        print(f'  runTimeoutSeconds: {cmd["runTimeoutSeconds"]}')
        print(")\n")
    
    # Сохранить команды в файл
    spawn_file = state_dir / "spawn_commands.json"
    with open(spawn_file, "w") as f:
        json.dump(spawn_commands, f, indent=2)
    
    print(f"💾 Commands saved to: {spawn_file}")
    print("\n✅ Office initialization complete!")


if __name__ == "__main__":
    main()
