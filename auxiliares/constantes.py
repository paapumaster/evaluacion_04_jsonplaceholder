BASE_URL = "https://jsonplaceholder.typicode.com"

ENDPOINTS = {
    "posts": f"{BASE_URL}/posts",
    "comments": f"{BASE_URL}/comments",
    "albums": f"{BASE_URL}/albums",
    "photos": f"{BASE_URL}/photos",
    "todos": f"{BASE_URL}/todos",
    "users": f"{BASE_URL}/users",
}

TIMEOUT_SEGUNDOS = 10

ESTADOS_VALIDOS_TODO = ("pendiente", "completada")