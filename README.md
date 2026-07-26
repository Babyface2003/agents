# 🤖 Multi-Agent RAG Platform (`agents`)

Событийно-ориентированная мультиагентная платформа на базе **Python**, **RabbitMQ**, **LangChain (HuggingFace)** и **Qdrant**. Платформа позволяет организовывать сквозное взаимодействие между агентами без жесткой связности компонентов.

---

## 🏛 Архитектура системы

Система построена на принципах **Event-Driven Architecture (EDA)**:
* **RabbitMQ** — брокер сообщений для обмена данными и командами между агентами.
* **Qdrant** — векторная база данных для хранения и поиска эмбеддингов.
* **LangChain & HuggingFace** — обработка текста и локальная векторизация (`sentence-transformers/all-MiniLM-L6-v2`), работающая без API-ключей и внешних блокировок.
* **`core/` (Ядро)** — транспортный слой и базовые классы. Падение одного агента не блокирует работу всей системы.

---

## 🚀 Быстрый запуск

### Требования
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) (запущенный)
* [Git](https://git-scm.com/)

### Шаги для запуска

1. **Склонируйте репозиторий:**
   ```bash
   git clone [https://github.com/Babyface2003/agents.git](https://github.com/Babyface2003/agents.git)
   cd agents
2. **Создание файла конфигурации окружения**
   ```bash
   cp .env.example .env
3. **Запуск платформы**
   ```bash
   docker-compose up --build
