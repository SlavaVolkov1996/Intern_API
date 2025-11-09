from flask import Flask
from flask_restful import Api, Resource

# создаем приложение, которое запускается и к нему добавляются какие-либо функции
app = Flask(__name__)  # Flask(__name__) это имя файла с которым работаем

resources_JOIN = {
    "user_id": 123,
    "username": "coder2025",
    "settings": {
        "theme": "dark",
        "notifications": True
    }
}


@app.route('/api/main/get', methods=['GET'])
def get():
    return resources_JOIN


def post(self):
    pass


def put(self):
    pass


def delete(self):
    pass


# проверка
if __name__ == '__main__':
    app.run(debug=True, port=8000, host='localhost')  # любые ошибки в терминал выводить
