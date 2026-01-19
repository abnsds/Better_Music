from langchain_core.tools import tool
from airtest.core.api import *
from PIL import Image

"""def preTouch(x:int,y:int):
    x = 1.332 * x - 15.5
    y = 0.947 * y + 2.3"""

@tool("点击",description="""此工具用于实现点击操作
    参数：
    x；点击点的横坐标
    y:点击点的纵坐标
    step:当前图像编号
    timestamp:时间戳，用于匹配文件名
    duration:长按的持续时间
    right_click:是否右键点击（Windows系统下适用）
    times:点击次数
    """)
def AgentTouch(x: float,y: float,step:int , timestamp:int, times=1, **kwargs) ->str:
    """此工具用于实现点击操作
    参数：
    x；点击点的横坐标
    y:点击点的纵坐标
    step:当前图像编号
    timestamp:时间戳，用于匹配文件名
    duration:长按的持续时间
    right_click:是否右键点击（Windows系统下适用）
    times:点击次数
    """
    # 使用传入的时间戳构建文件名
    img_path = f"./images/images{step}_{timestamp}.jpg"
    img = Image.open(img_path)
    width, height = img.size
    x_air = width/1000 * x
    y_air = height/1000 * y
    touch(v=(x_air,y_air),times=times,**kwargs)
    snapshot(img_path)
    return f"已成功点击{x},{y}"

@tool("键盘输入",description="""此工具用于实现键盘输入操作
    参数：
    input_text:要输入的文本内容
    step:当前图像编号
    timestamp:时间戳，用于匹配文件名
    """)
def AgentInput(input_text: str, step: int, timestamp: int) -> str:
    """此工具用于实现键盘输入操作
    参数：
    input_text:要输入的文本内容
    step:当前图像编号
    timestamp:时间戳，用于匹配文件名
    """
    # 使用传入的时间戳构建文件名
    img_path = f"./images/images{step}_{timestamp}.jpg"
    text(input_text)
    snapshot(img_path)
    return f"已成功输入文本: {input_text}"

