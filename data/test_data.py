OK_DATA = {
    'title': 'Тестовый пост', 'text': 'Текст тестового поста',
    'categoryCode': 'personal', 'privacyDisplay': 'SubscribersAndFriends'
}
UPDATED_DATA = {'title': 'Обновленный заголовок', 'text': 'Обновленный текст',
                'categoryCode': 'personal', 'privacyDisplay': 'SubscribersAndFriends'}
BAD_DATA = [
    {'title': '', 'text': 'Пост без заголовка',
     'categoryCode': 'personal', 'privacyDisplay': 'SubscribersAndFriends'},
    {'title': 'Пост без текста', 'text': '',
     'categoryCode': 'personal', 'privacyDisplay': 'SubscribersAndFriends'},
    {'title': 123, 'text': 'Тип отправленных данных не строка в заголовке',
     'categoryCode': 'personal', 'privacyDisplay': 'SubscribersAndFriends'},
    {'title': 'Тип отправленных данных не строка в тексте', 'text': 321,
     'categoryCode': 'personal', 'privacyDisplay': 'SubscribersAndFriends'}
]


BASE_URL = 'https://at-stg.sergey-dev.online/api'
