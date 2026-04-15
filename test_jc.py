# 使用提醒:
# 1. xbot包提供软件自动化、数据表格、Excel、日志、AI等功能
# 2. package包提供访问当前应用数据的功能，如获取元素、访问全局变量、获取资源文件等功能
# 3. 当此模块作为流程独立运行时执行main函数
# 4. 可视化流程中可以通过"调用模块"的指令使用此模块

import xbot
from xbot import print, sleep
from .import package
from .package import variables as glv
from urllib.parse import urlparse
from xbot._core import robot  # type: ignore

from .utils import get_xbot_activity_cache_folder, get_ppi
import os

def main(args):
    common_info = robot.execute(f'Common.CommonConfig', None)
    print(common_info.get("token"))
    # web_page = xbot.web.get_active('chrome')
    # captcha_all = web_page.find('拼图背景元素').get_bounding(to96dpi=True)
    # captcha_up = web_page.find('上拼图').get_bounding(to96dpi=True)
    # print(captcha_all)
    # print(captcha_up)

    # common_info = robot.execute(f"Common.CommonConfig", None)
    # print(common_info)
    # web_page = xbot.web.get_active('chrome')
    # svg_xml = web_page.find('微博四方格点选')
    # data = svg_xml.get_html()
    # print(data)
    # cache_folder = get_xbot_activity_cache_folder("activity_jfbym")
    # xbot.logging.info(f"Cache folder: {cache_folder}")
    # label_image_ele_path = os.path.join(cache_folder, "label_image_ele.png")
    # web_page = xbot.web.get_active('chrome')
    # web_page.start_monitor_network()
    # web_page.find('微博四方格点选_刷新元素').click()
    # data = web_page.get_responses(resource_type='Image')
    # web_page.stop_monitor_network()
    # # 将data[0]['body']中的base64写入label_image_ele_path
    # img_base64 = data[0]['body']
    # with open(label_image_ele_path, 'wb') as f:
    #     import base64
    #     f.write(base64.b64decode(img_base64))
    # print(f"图片已保存到: {label_image_ele_path}")
    # print(len(data))
    # web_page = xbot.web.get_active('chrome')
    # web_page.start_monitor_network()
    # web_page.find('Temu_弧形验证_刷新元素').click()
    # while True:
    #     vc_mid_cip = web_page.get_responses(url='https://www.temu.com/api/phantom/vc_mid_cip', resource_type='XHR')
    #     obtain_captcha = web_page.get_responses(url='https://www.temu.com/api/phantom/obtain_captcha', resource_type='XHR')
    #     if vc_mid_cip and obtain_captcha:
    #         break
    #     sleep(1)
    # web_page.stop_monitor_network()
    # print(vc_mid_cip[0]['body'])
    # print(obtain_captcha[0]['body'])
    # print(get_ppi())