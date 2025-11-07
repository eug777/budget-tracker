#readme.txt
# Budget Tracker

Простое приложение для учета личных расходов, созданное в Termux.

## Возможности
- Создание категорий расходов
- Учет ежедневных трат
- Просмотр статистики

## Запуск
```bash
python main.py
# .gitignore
cat > .gitignore << 'EOF'
*.db
__pycache__/
*.pyc
