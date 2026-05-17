from selenium.webdriver.common.by import By
from base.base_page import BasePage
from common.log_utils import logger

class SchemeDetailPage(BasePage):
    SCHEME_STYLE = (By.CLASS_NAME, "scheme-style")
    SCHEME_KEYWORDS = (By.CLASS_NAME, "scheme-keywords-item")
    SHARE_BUTTON = (By.XPATH, "//button[text()='分享方案']")
    SHARE_LINK = (By.ID, "shareLink")
    DELETE_BUTTON = (By.XPATH, "//button[text()='删除方案']")
    DELETE_CONFIRM = (By.XPATH, "//button[text()='确认删除']")

    def __init__(self, driver):
        super().__init__(driver)

    def get_scheme_style(self, case_name="scheme_detail"):
        style = self.get_element_text(self.SCHEME_STYLE, case_name)
        logger.info(f"方案风格：{style}")
        return style

    def get_scheme_keywords(self, case_name="scheme_detail"):
        keyword_elements = self.locate_elements(self.SCHEME_KEYWORDS)
        keywords = [elem.text.strip() for elem in keyword_elements]
        logger.info(f"方案关联关键词：{keywords}")
        return keywords

    def get_share_link(self, case_name="scheme_detail"):
        self.click_element(self.SHARE_BUTTON, case_name)
        share_link = self.locate_element(self.SHARE_LINK, case_name).get_attribute("value")
        logger.info(f"方案分享链接：{share_link}")
        return share_link

    def delete_scheme(self, case_name="scheme_detail"):
        self.click_element(self.DELETE_BUTTON, case_name)
        self.click_element(self.DELETE_CONFIRM, case_name)
        logger.info("确认删除方案")
        self.wait.until(lambda driver: "scheme-list" in driver.current_url)