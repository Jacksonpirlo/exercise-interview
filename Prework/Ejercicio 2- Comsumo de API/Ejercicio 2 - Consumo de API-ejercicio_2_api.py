import requests

url_api = "https://jsonplaceholder.typicode.com/users"
res = requests.get(url_api)

if res.status_code == 200:
    users = res.json();

    for user in users:
        print("Nombre:", user["name"]);
        print("Teléfono:", user["phone"]);
        print("Website:", user["website"]);
        print("Empresa:", user["company"]["name"]);
        print("-" * 40);
else:
    print("Error:", res.status_code);