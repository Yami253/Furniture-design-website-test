class ApiConfig:
    TEST_BASE_URL = "每个版本的测试环境URL"
    PRE_BASE_URL = "每个版本的预发布环境URL"

    HEADERS = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    DEFAULT_TIMEOUT = 5
    AI_INTERFACE_TIMEOUT = 30