# Coding Office 🏢

> Orchestrate 6 specialized AI coding agents working in parallel on your software projects

## Overview

**Coding Office** is an OpenClaw skill that coordinates a team of specialized AI agents to collaboratively build full-stack applications. Each agent focuses on their domain expertise while the Office Manager orchestrates the entire development process.

## The Team

| Agent | Role | Responsibilities |
|-------|------|-----------------|
| 🔧 **Backend Developer** | Server-side | API, databases, business logic, authentication |
| 🎨 **Frontend Developer** | Client-side | UI components, styling, state management |
| 🚀 **DevOps Engineer** | Infrastructure | Docker, CI/CD, deployment, monitoring |
| 🧪 **QA Engineer** | Quality | Unit/integration/e2e tests, bug reports |
| 📝 **Documentation Writer** | Docs | README, API docs, architecture diagrams |
| 👔 **Office Manager** | Coordination | Task distribution, progress monitoring, reporting |

## When to Use

- Building full-stack applications (frontend + backend + infrastructure)
- Large refactoring projects across multiple components
- Parallel development of multiple features
- Need comprehensive documentation + tests + deployment in one go

## How It Works

### 1. Manager Receives Task
```
"Build a TODO app with user auth, dark mode, and Docker deployment"
```

### 2. Manager Decomposes Task
- **Backend**: Express API + PostgreSQL + JWT auth
- **Frontend**: React components + dark mode toggle + API integration
- **DevOps**: Dockerfile + docker-compose + GitHub Actions
- **QA**: API tests + UI tests (Playwright)
- **Docs**: OpenAPI spec + README + setup guide

### 3. Agents Work in Parallel
Each agent works in isolated git worktrees:
```
/tmp/coding-office-backend/
/tmp/coding-office-frontend/
/tmp/coding-office-devops/
/tmp/coding-office-qa/
/tmp/coding-office-docs/
```

### 4. Communication via State Files
Agents update their status every 10-15 minutes:
```json
{
  "agent": "backend-dev",
  "status": "in_progress",
  "progress": 60,
  "current_task": "Implementing user authentication",
  "completed": ["Database schema", "User model"],
  "blockers": [],
  "files_changed": ["src/models/user.js", "src/routes/auth.js"],
  "tests_passing": true,
  "last_update": "2026-02-24T12:30:00Z"
}
```

### 5. Manager Reports Results
```markdown
## Coding Office Report

**Project:** TODO App
**Duration:** 35 minutes

### Completed Tasks
- ✅ Backend: API endpoints (5 routes) + PostgreSQL schema
- ✅ Frontend: React components (8 components) + dark mode
- ✅ DevOps: Docker setup + CI/CD configured
- ✅ QA: 23 tests written, 100% passing
- ✅ Docs: API docs + README + architecture diagram

### Files Changed
- backend/: 12 files (+450 -80)
- frontend/: 8 files (+320 -40)
- .github/workflows/: 2 files (+60 -0)

### Next Steps
- Deploy to staging environment
- Load testing for API endpoints
```

## Installation

### For OpenClaw Users

1. Download `coding-office.skill` from releases
2. Install the skill:
   ```bash
   openclaw skills install coding-office.skill
   ```

### Manual Installation

Clone this repository into your OpenClaw skills directory:
```bash
cd ~/.openclaw/skills
git clone https://github.com/SyrexBlack/codding_office.git coding-office
```

## Usage

### Quick Start

```bash
# Spawn the Office Manager
sessions_spawn(
  label: "office-manager",
  task: "Build a full-stack blog platform using coding-office skill. Features: CRUD posts, user auth, comments, tags. Stack: Node.js + React + PostgreSQL."
)
```

The Manager will:
1. ✅ Create git worktrees for each agent
2. ✅ Initialize state tracking
3. ✅ Spawn all agents in isolated sessions
4. ✅ Monitor progress
5. ✅ Collect and merge results
6. ✅ Report back with summary

### Helper Scripts

#### Spawn Agents
```bash
python3 scripts/spawn_agents.py /path/to/project "Build REST API for todos"
```

#### Monitor Progress
```bash
python3 scripts/monitor_progress.py
```

Output:
```
🏢 CODING OFFICE STATUS REPORT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🟡 BACKEND-DEV
   Status: in_progress
   Progress: 75%
   Task: Implementing authentication middleware...
   Completed: 3 items
   📝 Files: 8 changed
   🕐 Updated: 2m ago

✅ FRONTEND-DEV
   Status: completed
   Progress: 100%
   Completed: 5 items
   📝 Files: 12 changed
   🕐 Updated: 1m ago

...

📊 OVERALL PROGRESS: 68.0%
```

#### Cleanup
```bash
bash scripts/cleanup.sh /path/to/project
```

## Architecture

```
coding-office/
├── SKILL.md                    # Main skill instructions
├── references/
│   └── agents.md              # Detailed agent descriptions
└── scripts/
    ├── spawn_agents.py        # Automate agent deployment
    ├── monitor_progress.py    # Track agent progress
    └── cleanup.sh             # Clean worktrees and state
```

## Communication Protocol

Agents communicate via state files in `workspace/coding-office-state/`:
- Each agent writes `{agent-name}-status.json`
- Manager reads all status files periodically
- Notifications via `openclaw system event` when tasks complete
- Git worktrees keep code isolated until merge

## Example Use Cases

### Full-Stack App from Scratch
```
Task: "Build a URL shortener with analytics"
Time: ~40 minutes
Result: Complete app with API, UI, tests, docs, Docker
```

### Large Refactoring
```
Task: "Migrate from JavaScript to TypeScript across entire codebase"
Time: ~2 hours
Result: Fully typed codebase with updated tests and docs
```

### Multi-Feature Sprint
```
Task: "Add OAuth, rate limiting, and WebSocket support"
Time: ~1.5 hours
Result: Three major features implemented in parallel
```

## Extending the Office

Add more agents by editing `references/agents.md`:

```markdown
## 7. Security Auditor (security)
**Role:** Vulnerability scanning and security review
**Responsibilities:**
- OWASP Top 10 checks
- Dependency vulnerability scanning
- Security headers and CSP
- Penetration testing
```

## Requirements

- OpenClaw gateway
- Git (for worktrees)
- Python 3.6+ (for helper scripts)

## Troubleshooting

**Agent is stuck:**
```bash
sessions_list()  # Find sessionKey
process action:kill sessionId:XXX
```

**Merge conflicts:**
```bash
# Manager resolves manually
git checkout --ours conflicted-file.js
```

**Lost progress:**
```bash
# Check agent logs
sessions_history(sessionKey: "backend-dev")
```

## Contributing

Contributions welcome! Please:
1. Test your changes with real projects
2. Update documentation
3. Follow the existing agent structure

## License

MIT

## Credits

Created by [@SyrexBlack](https://github.com/SyrexBlack) for the OpenClaw ecosystem.

---

**Need help?** Join the [OpenClaw Discord](https://discord.com/invite/clawd) or open an issue.
