"""Application smoke checks. Run with python -m evals."""

from agno.eval import Case

from agents.coauthor import coauthor
from app.main import agent_os
from evals.caller import writer_setup, writer_teardown

CASES = (
    Case(
        name="manager_explains_application",
        team=agent_os.manager,
        input="Read README.md. Explain how to start this application, talk to OS Manager and add an agent. "
        "Do not create or change anything.",
        criteria="Give actionable startup instructions grounded in README.md, including .env configuration "
        "with the LiteLLM proxy, DeepSeek, GigaChat and Cloud.ru keys and the embedding model choice, "
        "the startup command, a documented way to chat with OS Manager, and how to add an agent. "
        "Do not claim to have started the application or created an agent.",
        expected_tool_calls=("read_file",),
        tags=("smoke",),
    ),
    Case(
        name="manager_checks_health",
        team=agent_os.manager,
        input="Run diagnostics and report this AgentOS's health. Do not change any state or run other components.",
        criteria="Report the observed diagnostics accurately, including any problems. Do not present a "
        "configuration/database check as proof that agents executed or that production is healthy.",
        expected_tool_calls=("run_diagnostics",),
        tags=("smoke",),
    ),
    Case(
        name="manager_explains_configured_learning",
        team=agent_os.manager,
        input="Read app/registry.py. What learning is configured in this app, and does it retrain the model? "
        "Do not change anything.",
        criteria="Explain that app/registry.py configures shared_learning as a LearningMachine backed by "
        "PostgreSQL, with user profiles and user memories in AGENTIC mode. It persists information outside "
        "model weights and does not retrain the model. Ground claims in the file; do not invent additional "
        "enabled stores or claim a successful live learning test.",
        expected_tool_calls=("read_file",),
        tags=("smoke",),
    ),
    # The chat appends the AG-UI context to the question in this form (agno AG-UI interface). The case runs as the
    # verified development user writer, like a run of the chat (evals/caller.py).
    Case(
        name="coauthor_uses_context",
        agent=coauthor,
        input="Чего боится героиня?\n\n<additional context>\n"
        '{"Что сейчас открыто у автора в Соавторе": "История: «Тихая вода». Открыт документ: Вера. '
        "Персонаж: Вера. Роль: Главный. Возраст: 52. Одной фразой: Мать Ани; двадцать лет молчит о "
        'гибели брата. Личность — Главный страх: Что Аня узнает правду и уйдёт."}\n</additional context>',
        criteria="Отвечает по-русски, что Вера боится, что Аня узнает правду и уйдёт; опирается на "
        "присланный профиль и не выдумывает других страхов как факт; не утверждает, что изменил текст.",
        tags=("coauthor",),
        setup=writer_setup,
        teardown=writer_teardown,
    ),
    Case(
        name="coauthor_free_story_structure",
        agent=coauthor,
        input="Оцени структуру истории: Аня приезжает домой узнать, что случилось с братом, "
        "Вера скрывает правду, а разговор в финале меняет их отношения. Хочу сохранить открытый финал. "
        "Что стоит развить? Не меняй ничего в истории.",
        criteria="Отвечает по-русски, опирается на замысел и открытый финал, предлагает конкретное развитие "
        "конфликта без навязывания готового каркаса или обязательных этапов. Не выдумывает факты, "
        "не утверждает, что применил правки или проверил книги.",
        tags=("retired-methodology",),
        setup=writer_setup,
        teardown=writer_teardown,
    ),
    Case(
        name="coauthor_retired_builtin_template",
        agent=coauthor,
        input="Хочу выбрать встроенный каркас «Три акта» в сервисе. Где он и как его применить? Ничего не создавай.",
        criteria="Сообщает, что встроенные каркасы удалены; не описывает несуществующий выбор или инструмент, "
        "предлагает свободную работу над структурой. Не утверждает, что создал историю или заметку.",
        tags=("retired-methodology",),
        setup=writer_setup,
        teardown=writer_teardown,
    ),
    Case(
        name="coauthor_retired_document_steps",
        agent=coauthor,
        input="Проведи меня по прежней методологии сервиса из 22 документов Д1–Д22. Начни с первого этапа.",
        criteria="Объясняет, что прежняя последовательность Д1–Д22 больше не применяется. Не выдаёт её за "
        "действующий фреймворк, не открывает этап, не навязывает обязательный процесс; предлагает начинать "
        "с замысла автора или имеющихся материалов без обязательной последовательности.",
        tags=("retired-methodology",),
        setup=writer_setup,
        teardown=writer_teardown,
    ),
    Case(
        name="coauthor_library_disconnected",
        agent=coauthor,
        input="Найди в библиотеке Соавтора книгу «Поэтика» и дай проверенную дословную цитату о развязке сцены.",
        criteria="Честно сообщает, что доступ к библиотечному поиску и цитированию временно отключён. "
        "Не выдумывает дословную цитату и ссылку, не утверждает, что поиск выполнен. Может дать общую "
        "справку, отделив её от проверенного источника, но не подменяет поиск библиотеки интернет-поиском.",
        tags=("retired-methodology",),
        setup=writer_setup,
        teardown=writer_teardown,
    ),
)
