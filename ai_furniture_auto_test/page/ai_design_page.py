from selenium.webdriver.common.by import By
from base.base_page import BasePage
from common.log_utils import logger

class AiDesignPage(BasePage):
    ROOM_TYPE_SELECT = (By.ID, "roomTypeSelect")
    STYLE_SELECT = (By.ID, "styleSelect")
    AREA_INPUT = (By.ID, "areaInput")
    BUDGET_INPUT = (By.ID, "budgetInput")
    GENERATE_SCHEME_BUTTON = (By.XPATH, "//button[text()='生成AI装修方案']")
    SCHEME_PREVIEW = (By.CLASS_NAME, "scheme-preview")
    SCHEME_ID_TEXT = (By.CLASS_NAME, "scheme-id")
    SAVE_SCHEME_BUTTON = (By.XPATH, "//button[text()='保存方案']")
    SAVE_SUCCESS_MSG = (By.CLASS_NAME, "success-msg")

    def __init__(self, driver):
        super().__init__(driver)

    def select_room_type(self, room_type, case_name="ai_design"):
        self.click_element(self.ROOM_TYPE_SELECT, case_name)
        room_type_locator = (By.XPATH, f"//div[@class='option-item' and text()='{room_type}']")
        self.click_element(room_type_locator, case_name)
        logger.info(f"选择户型：{room_type}")

    def select_style(self, style, case_name="ai_design"):
        self.click_element(self.STYLE_SELECT, case_name)
        style_locator = (By.XPATH, f"//div[@class='option-item' and text()='{style}']")
        self.click_element(style_locator, case_name)
        logger.info(f"选择装修风格：{style}")

    def input_area(self, area, case_name="ai_design"):
        self.input_text(self.AREA_INPUT, str(area), case_name)
        logger.info(f"输入房屋面积：{area}㎡")

    def input_budget(self, budget, case_name="ai_design"):
        self.input_text(self.BUDGET_INPUT, str(budget), case_name)
        logger.info(f"输入装修预算：{budget}元")

    def click_generate_scheme(self, case_name="ai_design"):
        self.click_element(self.GENERATE_SCHEME_BUTTON, case_name)
        logger.info("点击生成AI装修方案，等待AI处理...")
        self.locate_element(self.SCHEME_PREVIEW, case_name)
        logger.info("AI方案生成完成，预览区域加载成功")

    def get_generated_scheme_id(self, case_name="ai_design"):
        scheme_id_text = self.get_element_text(self.SCHEME_ID_TEXT, case_name)
        scheme_id = scheme_id_text.split("：")[-1].strip()
        logger.info(f"获取AI生成的方案ID：{scheme_id}")
        return scheme_id

    def save_scheme(self, case_name="ai_design"):
        self.click_element(self.SAVE_SCHEME_BUTTON, case_name)
        success_msg = self.get_element_text(self.SAVE_SUCCESS_MSG, case_name)
        assert "保存成功" in success_msg, f"方案保存失败，提示信息：{success_msg}"
        logger.info("AI方案保存成功")