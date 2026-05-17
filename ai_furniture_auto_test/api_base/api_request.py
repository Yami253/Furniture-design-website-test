import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from common.log_utils import logger
from api_base.api_config import ApiConfig

class ApiRequest:
    def __init__(self, env="test"):
        self.session = requests.Session()
        retry = Retry(total=2, backoff_factor=0.5, allowed_methods=["GET", "POST"])
        self.session.mount("https://", HTTPAdapter(max_retries=retry))
        self.session.mount("http://", HTTPAdapter(max_retries=retry))
        self.session.headers.update(ApiConfig.HEADERS)
        self.base_url = ApiConfig.TEST_BASE_URL if env == "test" else ApiConfig.PRE_BASE_URL

    def _get_timeout(self, is_ai_interface=False):
        return ApiConfig.AI_INTERFACE_TIMEOUT if is_ai_interface else ApiConfig.DEFAULT_TIMEOUT

    def get(self, url, params=None, is_ai_interface=False, **kwargs):
        try:
            full_url = f"{self.base_url}{url}"
            response = self.session.get(
                url=full_url,
                params=params,
                timeout=self._get_timeout(is_ai_interface),
                **kwargs
            )
            logger.info(f"GET请求成功：URL={full_url}，参数={params}，状态码={response.status_code}")
            return response.json()
        except Exception as e:
            logger.error(f"GET请求失败：URL={full_url}，错误信息={str(e)}")
            raise

    def post(self, url, json=None, data=None, is_ai_interface=False, **kwargs):
        try:
            full_url = f"{self.base_url}{url}"
            response = self.session.post(
                url=full_url,
                json=json,
                data=data,
                timeout=self._get_timeout(is_ai_interface),
                **kwargs
            )
            logger.info(f"POST请求成功：URL={full_url}，参数={json or data}，状态码={response.status_code}")
            logger.debug(f"POST响应数据：{response.json()}")
            return response.json()
        except Exception as e:
            logger.error(f"POST请求失败：URL={full_url}，错误信息={str(e)}")
            raise