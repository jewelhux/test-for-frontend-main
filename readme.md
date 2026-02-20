### Тестовое задание для фронтенд разработчика.

##### Задачи:

- Реализовать систему авторизации и аутентификации, используя JWT-токены;
- Реализовать систему рендеринга ответов в реальном времени используя SSE;
- Реализовать систему парсинга маркдаун разметки ответов в режиме реального времени. Ообратите внимание, ответы ключают таблицы и блоки кода.
- Реализовать "резиновую вёрстку" для фронтенда;
- Реализовать возможность прерывания ответа на фронте;

##### Дополнительные требования:

- Пожалуйста, используйте SCSS для вёрстки.
- Используйте React и React router.
- Используйте код из данного репозитория для запуска бекенда(инструкция по запуску start_backend.md).
- Используйте Redux Toolkit в качестве менеджера состояний

##### Прилжение должно содержать:

- Страницу авторизации.
- Кабинет пользователя (достаточно отображения поля username и кнопки выход).
- Страницу чат, где по нажатию одной из двух кнопок будет отправляться запрос на получение SSE ответа.
- Маркдаун парсер, для парсинга SSE ответов.

##### Сдача задания:

- Пожалуйста, упакуйте приложение в докер, с возможностью настройки адреса бекенда (по умолчанию адрес бекенда localhost:8000).
- Приложите инструкцию по запуску приложения.

---

## Что реализовано

- React + React Router приложение с 3 страницами:
  - `/login` - авторизация по JWT.
  - `/profile` - кабинет пользователя (поле `username` + выход).
  - `/chat` - получение потоковых SSE ответов (таблица/код) и их рендер.
- Управление состоянием через Redux Toolkit (`auth`, `chat`).
- Рендер markdown в реальном времени (таблицы и code blocks поддерживаются через `react-markdown` + `remark-gfm`).
- Возможность прервать ответ на фронте через `AbortController`.
- Адаптивная верстка на SCSS.
- Docker-упаковка фронтенда с настраиваемым адресом backend.

## Структура фронтенда

- `frontend/src/pages/LoginPage.jsx`
- `frontend/src/pages/ProfilePage.jsx`
- `frontend/src/pages/ChatPage.jsx`
- `frontend/src/features/auth/*`
- `frontend/src/features/chat/*`
- `frontend/src/styles/main.scss`

## Запуск приложения

1. Запустите backend и frontend:

```bash
docker compose up --build -d
```

2. Откройте:
- frontend: `http://localhost:3000`
- backend docs: `http://localhost:8000/docs`

3. Тестовые учетные данные:
- `username: root`
- `password: root`

## Настройка адреса backend для фронтенда

По умолчанию используется `http://localhost:8000`.

Можно переопределить через переменную окружения перед запуском:

```bash
BACKEND_URL=http://your-backend-host:8000 docker compose up --build -d
```

Для PowerShell:

```powershell
$env:BACKEND_URL="http://your-backend-host:8000"
docker compose up --build -d
```

## Запуск под ключ (PowerShell)

```powershell
.\run_app.ps1
```

С переопределением адреса backend:

```powershell
.\run_app.ps1 -BackendUrl "http://your-backend-host:8000"
```

## Если падает `npm install` в Docker

Можно указать альтернативный npm registry при сборке:

```powershell
$env:NPM_REGISTRY="https://registry.npmmirror.com"
docker compose build frontend --no-cache --progress=plain
docker compose up -d
```

Если вы за прокси, задайте также `HTTP_PROXY` и `HTTPS_PROXY` в окружении перед сборкой.

Если ошибка вида `npm error Invalid Version`, выполните принудительную пересборку без кэша:

```powershell
docker compose build frontend --no-cache --progress=plain
docker compose up -d
```

Если Docker Hub отвечает с `TLS handshake timeout` при загрузке `node:20-alpine`, используйте зеркальные образы:

```powershell
$env:NODE_IMAGE="public.ecr.aws/docker/library/node:20-alpine"
$env:NGINX_IMAGE="public.ecr.aws/docker/library/nginx:1.27-alpine"
docker compose build frontend --no-cache --progress=plain
docker compose up -d
```
