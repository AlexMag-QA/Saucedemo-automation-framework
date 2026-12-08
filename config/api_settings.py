JSONPLACEHOLDER_BASE_URL = (
    "https://jsonplaceholder.typicode.com"
)

DUMMYJSON_BASE_URL = (
    "https://dummyjson.com"
)

# HTTP timeouts (seconds)
API_CONNECT_TIMEOUT = 5
API_READ_TIMEOUT = 10

REQUEST_TIMEOUT = (
    API_CONNECT_TIMEOUT,
    API_READ_TIMEOUT,
)

# Playwright API timeout (milliseconds)
PLAYWRIGHT_API_TIMEOUT = 15_000