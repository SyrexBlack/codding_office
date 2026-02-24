#!/usr/bin/env python3
"""
Monitor Office Progress

Читает статусы всех агентов и показывает общий прогресс.
"""

import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List


def load_agent_status(state_dir: Path, agent_name: str) -> Dict:
    """Загружает статус агента"""
    status_file = state_dir / f"{agent_name}-status.json"
    if not status_file.exists():
        return {"agent": agent_name, "status": "not_started", "progress": 0}
    
    with open(status_file) as f:
        return json.load(f)


def format_status_emoji(status: str) -> str:
    """Эмодзи для статуса"""
    emoji_map = {
        "initialized": "🔵",
        "in_progress": "🟡",
        "completed": "✅",
        "blocked": "🔴",
        "not_started": "⚪"
    }
    return emoji_map.get(status, "❓")


def format_time_ago(timestamp_str: str) -> str:
    """Форматирует время 'X минут назад'"""
    if not timestamp_str:
        return "never"
    
    try:
        timestamp = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
        now = datetime.now(timestamp.tzinfo)
        delta = now - timestamp
        
        minutes = int(delta.total_seconds() / 60)
        if minutes < 1:
            return "just now"
        elif minutes < 60:
            return f"{minutes}m ago"
        else:
            hours = minutes // 60
            return f"{hours}h {minutes % 60}m ago"
    except:
        return "unknown"


def print_report(agents: List[str], state_dir: Path):
    """Печатает отчет о прогрессе"""
    print("\n" + "="*60)
    print("🏢 CODING OFFICE STATUS REPORT")
    print("="*60 + "\n")
    
    total_progress = 0
    statuses = []
    
    for agent_name in agents:
        status = load_agent_status(state_dir, agent_name)
        statuses.append(status)
        
        emoji = format_status_emoji(status.get("status", "not_started"))
        progress = status.get("progress", 0)
        total_progress += progress
        
        print(f"{emoji} {agent_name.upper()}")
        print(f"   Status: {status.get('status', 'unknown')}")
        print(f"   Progress: {progress}%")
        
        current_task = status.get("current_task")
        if current_task:
            print(f"   Task: {current_task[:60]}...")
        
        completed = status.get("completed", [])
        if completed:
            print(f"   Completed: {len(completed)} items")
        
        blockers = status.get("blockers", [])
        if blockers:
            print(f"   ⚠️  Blockers: {', '.join(blockers)}")
        
        files_changed = status.get("files_changed", [])
        if files_changed:
            print(f"   📝 Files: {len(files_changed)} changed")
        
        last_update = status.get("last_update")
        if last_update:
            print(f"   🕐 Updated: {format_time_ago(last_update)}")
        
        print()
    
    avg_progress = total_progress / len(agents) if agents else 0
    
    print("="*60)
    print(f"📊 OVERALL PROGRESS: {avg_progress:.1f}%")
    print("="*60 + "\n")
    
    # Проверка на блокеры
    blocked_agents = [s for s in statuses if s.get("status") == "blocked"]
    if blocked_agents:
        print("⚠️  BLOCKED AGENTS:")
        for status in blocked_agents:
            print(f"   - {status['agent']}: {', '.join(status.get('blockers', []))}")
        print()


def main():
    workspace = Path.home() / ".openclaw" / "workspace"
    state_dir = workspace / "coding-office-state"
    
    if not state_dir.exists():
        print("❌ Coding Office not initialized. Run spawn_agents.py first.")
        return
    
    agents = [
        "backend-dev",
        "frontend-dev",
        "devops",
        "qa",
        "docs"
    ]
    
    print_report(agents, state_dir)


if __name__ == "__main__":
    main()
