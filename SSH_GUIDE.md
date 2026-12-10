# Работа с Git по SSH и Pull Request

1. Генерация ключа: `ssh-keygen -t ed25519 -C "cyberbeznik@gmail.com"`
2. Добавление публичного ключа (`.pub`) в GitHub -> Settings -> SSH and GPG keys
3. Проверка соединения: `ssh -T git@github.com`
4. Привязка удалённого репозитория по SSH: `git remote add origin git@github.com:cyber95-CHE/git21-22-local-to-cloud.git`
5. Отправка ветки и создание Pull Request на GitHub.
