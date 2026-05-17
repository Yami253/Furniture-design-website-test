from selenium.webdriver.common.by import By
from base.base_page import BasePage
from common.log_utils import logger

class FurnitureSelectPage(BasePage):
    FURNITURE_CATEGORY = (By.XPATH, "//div[text()='{category}']")
    FURNITURE_ITEM = (By.XPATH, "//div[@class='furniture-item' and @data-name='{name}']")
    ADD_TO_SCHEME_BUTTON = (By.XPATH, "//button[text()='添加到方案']")
    FURNITURE_COUNT = (By.CLASS_NAME, "furniture-count")

    def __init__(self, driver):
        super().__init__(driver)

    def select_furniture_category(self, category, case_name="furniture_select"):
        category_locator = (By.XPATH, f"//div[text()='{category}']")
        self.click_element(category_locator, case_name)
        logger.info(f"选择家具分类：{category}")

    def select_furniture_item(self, furniture_name, case_name="furniture_select"):
        furniture_locator = (By.XPATH, f"//div[@class='furniture-item' and @data-name='{furniture_name}']")
        self.click_element(furniture_locator, case_name)
        logger.info(f"选择家具：{furniture_name}")

    def add_to_scheme(self, case_name="furniture_select"):
        self.click_element(self.ADD_TO_SCHEME_BUTTON, case_name)
        logger.info("点击添加到方案按钮")
        self.wait.until(lambda driver: self.get_furniture_count(case_name) > 0)

    def get_furniture_count(self, case_name="furniture_select"):
        count_text = self.get_element_text(self.FURNITURE_COUNT, case_name)
        count = int(count_text.strip())
        logger.info(f"方案中家具数量：{count}")
        return count