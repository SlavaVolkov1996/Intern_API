import requests  # Чтобы выполнять обращение по URL адресу, через PIP in/////

# какие-то ответы от сервера будут храниться в переменных

# requests.get по определенному адресу запрашивает что-либо, позволяет получить какие-либо данные
res_get = requests.get('http://localhost:8000/api/main/get')

# requests.post по определенному адресу отправляем что-либо
res_post = requests.post('http://localhost:8000/api/main/post')

# requests.put по определенному адресу обновляем что-либо
res_put = requests.put('http://localhost:8000/api/main/put')

# requests.delete по определенному адресу удаляем что-либо
res_delete = requests.delete('http://localhost:8000/api/main/delete')



print(res_get.json(), 'Запрос из базы выполнен ')
