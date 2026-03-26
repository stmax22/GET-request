import os
import requests

from requests import Response


class APIRequester:
    """Класс для выполнения GET-запросов к API."""

    def __init__(self, base_url: str) -> None:
        self.base_url = base_url

    def get(self, endpoint: str) -> Response:
        """Метод выполняет GET-запрос к указанному endpoint."""

        try:
            response = requests.get(f'{self.base_url}{endpoint}', timeout=15)
            response.raise_for_status()
            return response
        except requests.exceptions.RequestException:
            print('Возникла ошибка при выполнении запроса')
            raise


class SWRequester(APIRequester):
    """Класс для работы с полученными данными из GET-запросов."""

    def get_sw_categories(self) -> list[str]:
        """Метод возвращает список категорий."""

        response = self.get('/').json()
        return response.keys()

    def get_sw_info(self, sw_type: str) -> str:
        """Метод возвращает информацию по указанной категории."""

        endpoint = f'/{sw_type}/'
        response = self.get(endpoint)
        return response.text


def main() -> None:
    """Метод для скачивания данных."""

    base_url = 'https://swapi.py4e.com/api'
    requester = SWRequester(base_url)

    directory_name = 'data'
    os.makedirs(directory_name, exist_ok=True)

    categories = requester.get_sw_categories()
    for category in categories:
        category_data = requester.get_sw_info(category)
        file_path = os.path.join(directory_name, f'{category}.txt')
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(category_data)


if __name__ == '__main__':
    main()
