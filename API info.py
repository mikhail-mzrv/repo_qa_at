# POST v2/account/login-by-password
# авторизацию не тестируем!
#
#
# GET v2/account/posts
# Список постов залогиненного пользователя
# Возможные коды ошибок:
# AuthorizationRequired - Доступ ограничен. Требуется авторизация.
#
#
# POST v2/post/create
# Создание поста
# Возможные коды ошибок:
# AuthorizationRequired - Доступ ограничен. Требуется авторизация.
# AccessDenied - Доступ запрещен. У вас нет прав для выполнения этого действия.
# IsNewcomer - Аккаунт не подтвержден (Новичок).
# LimitIsExceeded - Превышено максимальное число публикаций в общую ленту. Возвращает дату начиная с которой такая публикация возможна, типа {nextGlobalPublishTime: value}.
# Body Parameters
# Name	   Description	                     Type     	Additional information
# Title    Заголовок (<= 100 символов)       string     Required
# Text     Текст (<= 50000 символов)         string     Required
#
#
# POST v2/post/{id}/update
# Редактирование поста
# Возможные коды ошибок:
# AuthorizationRequired - Доступ ограничен. Требуется авторизация.
# AccessDenied - Доступ запрещен. У вас нет прав для выполнения этого действия.
# IsNewcomer - Аккаунт не подтвержден (Новичок).
# NotFound - Пост не найден.
# LimitIsExceeded - Превышено максимальное число публикаций в общую ленту. Возвращает дату начиная с которой такая публикация возможна, типа {nextGlobalPublishTime: value}.
#
#
# POST v2/post/{id}/delete
# Удаление поста
# Возможные коды ошибок:
# AuthorizationRequired - Доступ ограничен. Требуется авторизация.
# AccessDenied - Доступ запрещен.
# NotFound - Объект не найден.
