import xbot
import xbot_visual
from . import package
from .package import variables as glv
import time
from xbot import print

def main(args):
    try:
        _xbot_retry_time = 0
        while _xbot_retry_time <= 3:
            try:
                web_page = xbot_visual.web.get(web_type="ie", mode="activated", value="", use_wildcard=False, silent_running=False, wait_load_completed=True, load_timeout="20", stop_load_if_load_timeout="handleExcept", open_page=False, url=None, _block=("main", 1, "获取已打开的网页对象"))
                _xbot_retry_time = 5
            except Exception as e:
                if _xbot_retry_time == 3:
                    raise e
                else:
                    xbot_visual.programing.log(type='info',text=e,_block=("main", 1,"获取已打开的网页对象"))
                _xbot_retry_time += 1
                time.sleep(3)
        xbot_visual.web.element.hover(browser=web_page, element=package.selector("图片_dx_captcha_basic_slider-img-hover_1"), simulate=True, delay_after="1", anchor_type="center", sudoku_part="MiddleCenter", offset_x="0", offset_y="0", timeout="20", _block=("main", 2, "鼠标悬停在元素上(web)"))
        xbot_visual.win32.click_mouse(is_move_mouse_before_click=False, point_x="0", point_y="0", relative_to="screen", move_speed="middle", button="left", click_type="down", hardware_driver_click=False, keys="null", delay_after="1", _block=("main", 3, "鼠标点击"))
        xbot_visual.win32.move_mouse(point_x="10", point_y="0", relative_to="currentmouseposition", move_speed="middle", delay_after="1", _block=("main", 4, "移动鼠标"))
        xbot_visual.win32.move_mouse(point_x="-20", point_y="0", relative_to="currentmouseposition", move_speed="middle", delay_after="1", _block=("main", 5, "移动鼠标"))
        web_element = xbot_visual.web.element.get_element(browser=web_page, select_type="xpath_selector", selector=None, css_selector="", xpath_selector="//div[@id='dx_captcha_basic_slider_1']", is_related_parent=False, parent=None, timeout="20", _block=("main", 6, "获取元素对象(web)"))
        slider_arr = xbot_visual.web.element.get_details(browser=web_page, element=web_element, operation="other", absolute_url=False, attribute_name="style", relative_to="screen", to96dpi=True, timeout="20", _block=("main", 7, "获取元素信息(web)"))
        拼图 = xbot_visual.web.element.get_element(browser=web_page, select_type="xpath_selector", selector=None, css_selector="", xpath_selector="//div[@id='dx_captcha_basic_sub-slider_1']", is_related_parent=False, parent=None, timeout="20", _block=("main", 8, "获取元素对象(web)"))
        captcha_arr = xbot_visual.web.element.get_details(browser=web_page, element=拼图, operation="other", absolute_url=False, attribute_name="style", relative_to="screen", to96dpi=True, timeout="20", _block=("main", 9, "获取元素信息(web)"))
        xbot_visual.win32.click_mouse(is_move_mouse_before_click=False, point_x="0", point_y="0", relative_to="screen", move_speed="middle", button="left", click_type="up", hardware_driver_click=False, keys="null", delay_after="1", _block=("main", 10, "鼠标点击"))
        slider_px = xbot_visual.programing.variable(value=lambda: slider_arr.split(":")[1].strip().split("px")[0]
        , _block=("main", 11, "设置变量"))
        captcha_px = xbot_visual.programing.variable(value=lambda: captcha_arr.split(":")[-1].strip().split("px")[0]
        , _block=("main", 12, "设置变量"))
        muti_num = xbot_visual.programing.variable(value=lambda: round(float(captcha_px)/int(slider_px),1)
        , _block=("main", 13, "设置变量"))
        xbot_visual.programing.log(type="info", text=slider_px, _block=("main", 14, "打印日志"))
        xbot_visual.programing.log(type="info", text=captcha_px, _block=("main", 15, "打印日志"))
        xbot_visual.programing.log(type="info", text=muti_num, _block=("main", 16, "打印日志"))
        _ = xbot_visual.process.run(process="std_slider_captcha", package=__name__, inputs={
            "web_page": lambda: web_page,
            "background_ele": package.selector("图形_1"),
            "slider_ele": package.selector("图片_dx_captcha_basic_slider-img-hover_1_2"),
            "retry_count": lambda: 5,
            "offset": lambda: 0,
            "engine": "",
            "speed": lambda: muti_num,
            "ym_token": "",
            "refresh_elem": None,
            }, outputs=[
        ], _block=("main", 17, "调用流程"))
    finally:
        pass
