from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from common.log_utils import logger
from common.screenshot_utils import take_screenshot

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15, poll_frequency=0.5)
        self.driver.implicitly_wait(5)
        self.driver.maximize_window()

    def locate_element(self, locator, case_name="unknown_case"):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            logger.info(f"成功定位元素：{locator}")
            return element
        except TimeoutException:
            logger.error(f"超时未找到元素：{locator}")
            take_screenshot(self.driver, case_name)
            raise

    def locate_elements(self, locator):
        try:
            elements = self.wait.until(EC.presence_of_all_elements_located(locator))
            logger.info(f"成功定位多个元素：{locator}，数量：{len(elements)}")
            return elements
        except TimeoutException:
            logger.error(f"超时未找到多个元素：{locator}")
            raise

    def click_element(self, locator, case_name="unknown_case"):
        element = self.locate_element(locator, case_name)
        try:
            element.click()
            logger.info(f"点击元素：{locator}")
        except Exception as e:
            logger.error(f"点击元素失败：{locator}，错误信息：{str(e)}")
            take_screenshot(self.driver, case_name)
            raise

    def input_text(self, locator, text, case_name="unknown_case"):
        element = self.locate_element(locator, case_name)
        try:
            element.clear()
            element.send_keys(text)
            logger.info(f"向元素 {locator} 输入文本：{text}")
        except Exception as e:
            logger.error(f"输入文本失败：{locator}，错误信息：{str(e)}")
            take_screenshot(self.driver, case_name)
            raise

    def get_element_text(self, locator, case_name="unknown_case"):
        element = self.locate_element(locator, case_name)
        try:
            text = element.text
            logger.info(f"获取元素 {locator} 文本：{text}")
            return text
        except Exception as e:
            logger.error(f"获取元素文本失败：{locator}，错误信息：{str(e)}")
            take_screenshot(self.driver, case_name)
            raise

    def get_current_url(self):
        url = self.driver.current_url
        logger.info(f"当前页面URL：{url}")
        return url

    def switch_to_url(self, url):
        self.driver.get(url)
        logger.info(f"跳转到URL：{url}")