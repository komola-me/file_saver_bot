# 📁 FileSaver Bot

A **Telegram bot** built with [Aiogram 3](https://docs.aiogram.dev/en/latest/) and [SQLAlchemy](https://docs.sqlalchemy.org/en/20/), designed to **save, organize, and manage files** into custom categories.
It supports documents, photos, videos, and audios – all neatly stored and retrievable from Telegram.

---

## 🚀 Features

- 🔐 User-specific categories for organizing files
- 📂 Upload and retrieve files with captions
- 🖼 Supports **documents, photos, videos, audios**
- 📑 Pagination for large categories
- 🗂 SQLite/PostgreSQL support with Alembic migrations

---

## 🛠 Tech Stack

- **Python 3.10+**
- **Aiogram 3** – Telegram Bot Framework
- **SQLAlchemy** – ORM
- **Alembic** – Migrations
- **PostgreSQL** (or SQLite for local dev)

---

## ⚙️ Installation

1. **Clone repo**
   ```bash
   git clone https://github.com/your-username/filesaver-bot.git
   cd filesaver-bot
   ```

2. **Create virtual environment**
    ```bash
    python -m venv .venv
    source .venv/bin/activate   # Linux / macOS
    .venv\Scripts\activate      # Windows
    ```

3. **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4. **Configure environment variables**
    Create a .env file in the project root:
    ```bash
    BOT_TOKEN=your_telegram_bot_token
    DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/filesaver_db
    ```

5. **Run migrations**
    ```bash
    alembic upgrade head
    ```

6. **Start the bot**
    ```bash
    python -m app.main
    ```

## 📖 Usage

1. Start the bot in Telegram

2. Create categories to organize your files

3. Upload files (documents, photos, videos, audios) into categories

4. Retrieve files anytime with inline keyboards & pagination

5. Use the ➕ Add new file button to quickly add more files

## 📂 Project Structure
```bash
filesaver-bot/
│── app/
│   ├── bot.py           # Bot entry point
│   ├── models.py          # SQLAlchemy models
│   ├── database.py
│   ├── middlewares.py
│   ├── services/          # Business logic (files, users)
│   ├── keyboards         # Inline keyboard generators
│   ├── handlers/          # Aiogram handlers
│── alembic/            # Alembic migrations
│── pyproject.toml
│── README.md
│── .env.example
```

## 🤝 Contributing

Contributions are welcome! 🚀

    -Fork the repo
    -Create a feature branch
    -Submit a PR 🎉

## 💡 Author
Made with 💙 by [komola-me]
For educational purposes only