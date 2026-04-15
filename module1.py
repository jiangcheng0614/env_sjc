# 使用提醒:
# 1. xbot包提供软件自动化、数据表格、Excel、日志、AI等功能
# 2. package包提供访问当前应用数据的功能，如获取元素、访问全局变量、获取资源文件等功能
# 3. 当此模块作为流程独立运行时执行main函数
# 4. 可视化流程中可以通过"调用模块"的指令使用此模块

import xbot
from xbot import print, sleep, web
from .import package
from .package import variables as glv
from . import std_slider_captcha
import re
import os
from .utils import get_ppi
import subprocess
import re
import os

def get_screen_dpi():
    # 获取屏幕分辨率
    with open("/sys/class/graphics/fb0/virtual_size", "r") as f:
        width_px, height_px = map(int, f.read().strip().split(","))

    # 获取屏幕物理尺寸（毫米）
    with open("/sys/class/graphics/fb0/physical_size", "r") as f:
        width_mm, height_mm = map(int, f.read().strip().split(","))

    # 将物理尺寸从毫米转换为英寸（1英寸 = 25.4毫米）
    width_inch = width_mm / 25.4
    height_inch = height_mm / 25.4

    # 计算水平和垂直DPI
    dpi_x = width_px / width_inch
    dpi_y = height_px / height_inch

    # 返回水平DPI（通常用于缩放计算）
    return dpi_x

# 调用函数并打印DPI


# 调用函数并打印DPI
# dpi = get_screen_dpi()
# print(f"屏幕DPI: {dpi:.2f}")
# def handle_std_capture(web_page):
#     code = """
#     function (context, args) {
#         const iframe = document.getElementById('alibaba-login-box');
#         var elem = iframe.contentWindow.document.getElementById('scratch-captcha-question-container');
#         return elem.getAttribute("style")
#     }
#     """
#     js_result = web_page.execute_javascript(code)
#     width = re.search(r"(\d+)", js_result).group(1)
#     print(width)

from urllib.parse import urlparse

def main(args):


    from xbot._core import robot
    common_info = robot.execute(f'Common.CommonConfig', None)
    common_info = robot.execute(f'Common.CommonConfig', None)
    
    token = common_info.get("token")
    web_api = common_info.get("webApi")
    is_publish_client = common_info.get("isPublicClient")

    parsed = urlparse(web_api)
    is_ssl = parsed.scheme.lower() == 'https'
    host = parsed.hostname 


    # 公有云客户端
    if is_publish_client:
        host = "api.yingdao.com"
        is_ssl = True

    print(is_ssl, host)