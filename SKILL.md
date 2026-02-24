---
name: coding-office
description: Orchestrate 6 specialized coding agents (backend, frontend, devops, qa, docs, manager) working in parallel on software projects. Use when building full-stack applications, managing complex multi-component projects, or needing coordinated development across different technical domains. The Office Manager coordinates tasks, monitors progress, and reports back.
---

# Coding Office

Система из 6 специализированных агентов для параллельной разработки сложных проектов.

## Агенты

Подробное описание каждого агента в [references/agents.md](references/agents.md).

**Краткий список:**

1. **Backend Developer** - API, БД, серверная логика
2. **Frontend Developer** - UI, компоненты, интеграция
3. **DevOps Engineer** - Docker, CI/CD, деплой
4. **QA Engineer** - тесты, проверка качества
5. **Documentation Writer** - README, API docs, архитектура
6. **Office Manager** - координация, мониторинг, отчеты

## Когда использовать

- Полнофункциональное приложение (frontend + backend + инфра)
- Рефакторинг большой кодовой базы
- Множество параллельных фич/исправлений
- Нужна документация + тесты + деплой одновременно

## Как работает

### 1. Инициализация проекта

```bash
# Создать структуру state для коммуникации агентов
mkdir -p workspace/coding-office-state
```

### 2. Запуск Office Manager

Manager — это главный агент, который координирует всех остальных.

```bash
# Spawn manager в изолированной сессии
sessions_spawn(
  agentId: "main",
  label: "office-manager",
  task: "Act as Office Manager for coding-office skill. Coordinate backend-dev, frontend-dev, devops, qa, docs agents. Task: [описание проекта]",
  runTimeoutSeconds: 3600
)
```

Manager автоматически:
- Декомпозирует задачу
- Создаст git worktrees для каждого агента
- Запустит агентов в фоне через `sessions_spawn`
- Будет мониторить прогресс

### 3. Manager запускает агентов

Для каждого агента Manager создает:

```bash
# Worktree для изоляции
git worktree add /tmp/coding-office-backend main

# Spawn агента
sessions_spawn(
  agentId: "main",
  label: "backend-dev",
  task: "You are Backend Developer. Work in /tmp/coding-office-backend. Task: [конкретная задача]. Write status to workspace/coding-office-state/backend-status.json when done.",
  runTimeoutSeconds: 1800
)
```

### 4. Мониторинг прогресса

Manager периодически проверяет:

```bash
# Статус всех агентов
sessions_list(kinds: ["isolated"], limit: 10)

# Читает статус-файлы
cat workspace/coding-office-state/*-status.json
```

### 5. Сборка результатов

Когда все агенты завершили:

```bash
# Manager собирает изменения из worktrees
cd /tmp/coding-office-backend && git diff main > backend.patch
cd /tmp/coding-office-frontend && git diff main > frontend.patch

# Применяет в основной ветке или создает PR
git apply backend.patch frontend.patch
```

### 6. Отчет для Гриши

Manager формирует итоговый отчет:

```markdown
## Coding Office Report

**Project:** [название]
**Duration:** [время]

### Completed Tasks

- **Backend**: ✅ API endpoints created (3 routes)
- **Frontend**: ✅ UI components built (5 components)
- **DevOps**: ✅ Docker setup + CI/CD configured
- **QA**: ✅ 23 tests written, 100% passing
- **Docs**: ✅ API docs + README updated

### Files Changed
- backend/: 12 files (+450 -80)
- frontend/: 8 files (+320 -40)
- .github/workflows/: 2 files (+60 -0)

### Next Steps
[рекомендации]
```

## Communication Protocol

Агенты общаются через **state files** в `workspace/coding-office-state/`:

```json
// backend-status.json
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

Manager читает эти файлы для мониторинга.

## Правила для агентов

1. **Изоляция**: каждый агент работает в своем worktree
2. **Статусы**: обновлять `{agent}-status.json` каждые 10-15 минут
3. **Уведомления**: при завершении запустить `openclaw system event --text "✅ {agent} completed: {summary}" --mode now`
4. **Коммиты**: делать атомарные коммиты с префиксом `[{agent}]`
5. **Конфликты**: при обнаружении конфликта записать в blockers и сообщить Manager

## Пример: Full-Stack TODO App

```bash
# Grisha запускает
sessions_spawn(
  label: "office-manager",
  task: "Build a full-stack TODO app using coding-office skill. Features: CRUD todos, user auth, dark mode. Stack: Node.js + Express + React. Deploy ready."
)

# Manager декомпозирует:
# - backend-dev: Express API + PostgreSQL schema + auth middleware
# - frontend-dev: React components + dark mode toggle + API integration
# - devops: Dockerfile + docker-compose + GitHub Actions CI
# - qa: API tests + UI tests (Playwright)
# - docs: OpenAPI spec + README with setup instructions

# Через 30-40 минут Manager отчитывается:
# ✅ TODO app готов, 35 tests passing, docker-compose up работает
```

## Расширение

Можно добавить больше агентов:

- **Security Auditor** - проверка уязвимостей
- **Performance Engineer** - оптимизация
- **UI/UX Designer** - прототипы и дизайн

Добавить в `references/agents.md` и обновить Manager логику.

## Troubleshooting

**Агент завис:**
```bash
# Manager может убить зависший процесс
sessions_list()  # найти sessionKey
process action:kill sessionId:XXX
```

**Конфликт изменений:**
```bash
# Manager разрешает вручную или через git rerere
git checkout --ours conflicted-file.js
```

**Потеря статуса:**
```bash
# Проверить последние логи агента
sessions_history(sessionKey: "office-manager")
```

---

**Важно**: Этот skill требует активного Office Manager. Без него агенты не будут координироваться. Всегда начинай с запуска Manager.
