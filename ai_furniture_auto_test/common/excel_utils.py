from openpyxl import load_workbook
import os
from common.log_utils import logger

def read_excel(file_path, sheet_name):
    abs_path = os.path.abspath(file_path)
    try:
        wb = load_workbook(abs_path)
        sheet = wb[sheet_name] if sheet_name in wb.sheetnames else wb.active
        max_row = sheet.max_row
        max_col = sheet.max_column
        data = []
        for row in range(2, max_row + 1):
            row_data = []
            for col in range(1, max_col + 1):
                cell_value = sheet.cell(row=row, column=col).value or ""
                row_data.append(cell_value)
            data.append(tuple(row_data))
        logger.info(f"成功读取Excel文件：{abs_path}，sheet={sheet_name}，数据条数={len(data)}")
        wb.close()
        return data
    except Exception as e:
        logger.error(f"读取Excel文件失败：{abs_path}，错误信息={str(e)}")
        raise