from selenium.webdriver.common.by import By
from base.base_page import BasePage
from common.log_utils import logger

class HomePage(BasePage):
    AI_DESIGN_ENTRY = (By.XPATH, "//a[text()='AI装修设计']")
    KEYWORD_GENERATE_ENTRY = (By.XPATH, "//a[text()='AI关键词生成']")
    MY_SCHEME_ENTRY = (By.XPATH, "//a[text()='我的方案']")

    def __init__(self, driver):
        super().__init__(driver)
        self.home_url = "https://test-ai-furniture.com/home"

    def open_home_page(self):
        self.switch_to_url(self.home_url)
        logger.info("打开首页成功")

    def click_ai_design_entry(self):
        self.click_element(self.AI_DESIGN_ENTRY, "home_click_ai_design")
        logger.info("点击AI设计入口，跳转中...")

    def click_keyword_generate_entry(self):
        self.click_element(self.KEYWORD_GENERATE_ENTRY, "home_click_keyword")
        logger.info("点击关键词生成入口，跳转中...")

    def click_my_scheme_entry(self):
        self.click_element(self.MY_SCHEME_ENTRY, "home_click_my_scheme")
        logger.info("点击我的方案入口，跳转中...")