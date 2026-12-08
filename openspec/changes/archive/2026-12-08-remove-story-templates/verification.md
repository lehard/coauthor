# Проверки remove-story-templates

## Состав библиотеки и авторские данные

- 2026-12-08, чтение production через `./scripts/sources.sh list` и список Markdown-файлов `/srv/authorled/sources`: пять одинаковых источников в индексе и каноне — Aristotle «Поэтика» (89 фрагментов), Bordwell «Narration in the Fiction Film» (1197), Chatman «Story and Discourse» (596), Genette «Narrative Discourse» (530), Johnstone «Impro» (519). Прежняя методология продукта Д1–Д22 не обнаружена. Повторная сверка в apply дала те же пять записей и те же количества. Ничего не удалено и не загружено.
- Локальная известная папка исходных книг `/Users/Shared/Workspace/coauthor-context/Книги по сценариям` содержит материалы Bordwell, Chatman, Genette и Johnstone, без отдельного материала Д1–Д22. Отдельного файла старой методологии в репозитории нет. После разрешения владельца стенд запущен; список локального индекса `ai` получен через тот же модуль `sources` в установленном окружении, проверенном на совпадение всех закреплённых зависимостей (штатная команда `dev.sh sources list` не дождалась lock кэша uv). Локальная библиотека пуста; материал Д1–Д22 не обнаружен. Путь канона должен быть задан владельцем явно; пример `~/canon` из README не является существующей папкой.
- `coauthor` не получает `shared_knowledge`, а библиотечные функции `search_sources` и `cite_source` исключены из зарегистрированного набора инструментов; загрузка, поиск и проверка цитат оставлены в исходниках без изменений. Не было операций с БД историй, миграций, очистки авторских данных или деплоя.

## Результаты

- `openspec validate remove-story-templates`: успешно.
- `ruff format` и `ruff check` изменённых Python-файлов: успешно.
- `pytest tests/test_story_routes.py::test_template_contract_removed tests/test_coauthor_tools.py::test_no_tool_deletes_trashes_or_decides tests/test_coauthor_tools.py::test_every_change_waits_for_an_answer` (из `agno/`): 3 passed.
- Документальный аудит: действующие планы и глоссарий Д1–Д22 удалены, старые ADR помечены как отменённые в части методологии, исторический пример этапного утверждения исключён из карты контекста. В действующем UI нет старых ссылок; сайт уже не обещал 22 этапа. Архивные изменения и исходные исследования не переписывались.
- Первый запуск стенда вернул Docker API 500, после повторного запуска сервисы достигли healthy (команда завершилась по раннему health-отказу Phoenix, который затем стал healthy). В dev-базе worktree выполнены штатные миграции и экспорт JWKS; хостовый API поднят с установленными закреплёнными зависимостями после остановки ожидания блокировки uv. Временные хостовые процессы API и Vite остановлены по окончании проверок; общий Docker-стенд оставлен запущенным.
- 18 тестов канона/разбиения и закрытости библиотеки без БД прошли; набор действий прочитан (86 случаев).
- Через TestClient: все семь JSON-значений прежнего поля и multipart отвергнуты (422 с именем поля), удалённый маршрут — 404.
- `npm run build --prefix site`: успешно, проверка статического сайта зелёная.
- Живой локальный API в базе worktree: создан пустой сценарий с выбранным цветом, импортирован Fountain с выбранным цветом, старое поле `template` отклонено без добавления истории. Утверждённые пользовательские данные вне worktree не затронуты.
- `python -m evals --tag retired-methodology`: первый прогон отказал из-за отсутствующей подписки нового dev-пользователя; она штатно создана через авторизованный `GET /api/v1/me`. Повторный прогон: 4/4 PASS (DeepSeek, Agno judge). Проверены тексты ответов и фактические инструменты: в общем разборе только `list_story_documents`, `list_story_notes`, `search_story`, `read_screenplay` (вернули отказ из-за отсутствия контекста драфта, ответ честно опирался на описанный замысел), в трёх остальных случаях вызовов не было. Ни одного вызова снятых инструментов, интернет-поиска или изменения истории. Отчёты сохранены в `tmp/retired-methodology-evals*.json` (локально).
- `/showcase` открыт в браузере: поповер источников содержит «Заметка · Замысел истории» и «Синопсис · Развитие истории», текст старых стадий заменён. Сборка web прошла; первый экран 287.8 KB gzip при бюджете 300 KB.
- Playwright (подлинный вход development writer): режим `api` — полка, диалог без выбора каркаса и без запросов `story-templates`, создание пустого текста, выбранный малиновый цвет и импорт Fountain с выбранным цветом — успешно.
- Playwright (подлинный вход development writer, `VITE_DATA_SOURCE=fixtures`): пустой сценарий и цвет работают, импорт явно отклоняется, запросов списка каркасов не было. Оба UI-режима проверены.
- `./scripts/validate.sh`: успешно (ruff, mypy 197 файлов, границы auth и billing, обе цепочки Alembic по одному head, линт/типы/сборки web и site, контраст, редактор, чат, нативный UI, бренд и токены). В оболочке снят `BASH_ENV`, чтобы исполняемые файлы брались из одного проектного окружения.
- `./scripts/dev.sh test`: 1211 passed, 3 warnings, 0 failed (PostgreSQL, ClamAV, чистая база `ai_test_remove_story_templates`). Предупреждения: два о deprecated `asyncio.iscoroutinefunction` в Agno, одно о `regconfig` в SQLAlchemy при сравнении схем.

## Verification (перед архивом)

| Dimension | Status |
|---|---|
| Completeness | 12/12 tasks, 11 added/modified requirements mapped, 6 removals confirmed |
| Correctness | 11/11 implemented; API, web, agent, library scenarios verified by tests, live checks and source inventory |
| Coherence | D1–D5 followed; static registration, unchanged database model and library, no compatibility flags |

CRITICAL: нет.

WARNING: модельный кейс свободного разбора использует присланный контекст замысла, не привязанный к реальному драфту; агент честно сообщил отказ чтения, поэтому подтверждено ненавязывание каркаса, но не отдельный сквозной замер рассуждений на тексте сохранённого драфта. Защита и работа с драфтом покрыты действующими тестами, запросы свободного анализа добавлены в набор действий. Нужный будущему фреймворку замер — отдельный change. При инвентаризации собственного материала Д1–Д22 не обнаружено; сценарий его исключения условный, операция удаления не выполнялась.

SUGGESTION: нет.

Синхронизированы `api/agents` (3 modified, 1 added, 2 removed), `api/stories` (1 modified, 1 added, 3 removed), `web/workspace` (4 modified, 1 removed) и `sources/library` (1 added). Сопоставление всех delta-блоков с мастер-спеками проверено; требования вне delta неизменны. `openspec validate --specs`: 48 passed, 0 failed, предупреждения о длине существующих требований (>500 символов), их разбиение вне scope. Готово к архиву.

После архива и merge `origin/main` (Already up to date): повторный `./scripts/validate.sh` — успешно; целевой pytest для `test_story_routes.py`, `test_import_routes.py`, `test_coauthor_tools.py`, `test_sources.py` — 143 passed; `git diff --check` — чисто.

## Сервер (2026-12-08, релиз v0.3.32)

- [Deploy](https://github.com/lehard/coauthor/actions/runs/48079712777) завершён успешно: validate, сборки web и site, деплой, проверки сайта, манифестов и админки.
- На сервере `HEAD` соответствует тегу `v0.3.32` (`fd7d7a9`), обе ссылки `current` указывают на этот релиз. `agentos-migrate` и остальные одноразовые сервисы завершились с кодом 0, `agentos-api` работает; PostgreSQL, ClamAV, LiteLLM, Phoenix и Authentik healthy. Версии схем: `0020_suggestion_paragraphs` и `b0002_tool_usage_records` (новых миграций нет).
- Перед обновлением создана резервная копия `20261208T142027Z-v0.3.32.dump` (42 685 770 байт); проверка `pg_restore --list` прошла в deploy. Phoenix слушает только `127.0.0.1:6006`.
- `https://app.soavtor.app/` и `/os/health` — 200, `/os/agents` без токена — 401, MCP initialize без токена — 401 с Bearer challenge. `scripts/auth_check.sh` на сервере — все 5 проверок успешны. Повторные `deploy/check_site.sh` и `deploy/check_manifest.sh` — успешны (включая 404 и отказ пустого beta-запроса с 422).
- Не проверялось в production после входа сценариста: создание и импорт сценария без выбора каркаса, свободный разбор текста соавтором; эти сценарии проверены локально до релиза. Модельные вызовы в ходе серверной проверки не выполнялись.
