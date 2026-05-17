from selenium.webdriver.common.by import By
from base.base_page import BasePage
from common.log_utils import logger

class KeywordGeneratePage(BasePage):
    USER_PROMPT_INPUT = (By.ID, "userPromptInput")
    GENERATE_KEYWORD_BUTTON = (By.XPATH, "//button[text()='生成装修关键词']")
    GENERATED_KEYWORDS_LIST = (By.CLASS_NAME, "keywords-item")
    APPLY_KEYWORDS_BUTTON = (By.XPATH, "//button[text()='应用到AI设计']")
    CLEAR_INPUT_BUTTON = (By.XPATH, "//button[@class='clear-btn']")

    def __init__(self, driver):
        super().__init__(driver)

    def input_user_prompt(self, prompt, case_name="keyword_generate"):
        self.input_text(self.USER_PROMPT_INPUT, prompt, case_name)

    def click_clear_input(self, case_name="keyword_generate"):
        self.click_element(self.CLEAR_INPUT_BUTTON, case_name)
        logger.info("清空用户提示词输入框")

    def click_generate_keyword(self, case_name="keyword_generate"):
        self.click_element(self.GENERATE_KEYWORD_BUTTON, case_name)
        logger.info("点击生成关键词，等待AI返回结果...")
        self.locate_elements(self.GENERATED_KEYWORDS_LIST)
        logger.info("关键词生成完成，列表加载成功")

    def get_generated_keywords(self, case_name="keyword_generate"):
        keyword_elements = self.locate_elements(self.GENERATED_KEYWORDS_LIST)
        generated_keywords = [elem.text.strip() for elem in keyword_elements]
        logger.info(f"UI页面生成的关键词：{generated_keywords}")
        return generated_keywords

    def apply_keywords_to_design(self, case_name="keyword_generate"):
        self.click_element(self.APPLY_KEYWORDS_BUTTON, case_name)
        logger.info("应用关键词到AI设计，跳转至AI设计页")
        self.wait.until(lambda driver: "ai-design" in driver.current_url)
        logger.info(f"跳转至AI设计页，当前URL：{self.get_current_url()}")