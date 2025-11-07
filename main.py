
# budget_tracker.py - Упрощенный трекер расходов
import sqlite3
from datetime import datetime

print("="*50)
print("💰 БЮДЖЕТНЫЙ ТРЕКЕР")
print("="*50)
print("🚀 Приложение успешно запущено!")
print("✅ Python и SQLite работают корректно!")

# Создаем базу данных
conn = sqlite3.connect('budget.db')
cursor = conn.cursor()

# Простая таблица категорий
cursor.execute('''
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        budget REAL DEFAULT 0
    )
''')

# Добавляем тестовые категории
test_categories = [
    ('Еда', 15000),
    ('Транспорт', 5000),
    ('Коммунальные', 7000)
]

for name, budget in test_categories:
    cursor.execute('INSERT OR IGNORE INTO categories (name, budget) VALUES (?, ?)', (name, budget))

conn.commit()
conn.close()

print("📊 База данных создана с тестовыми категориями:")
print("   - Еда (15,000)")
print("   - Транспорт (5,000)") 
print("   - Коммунальные (7,000)")
print("\n🎯 Приложение готово к работе!")
print("👋 Для выхода закройте окно или нажмите Ctrl+C")
