from langchain.agents import create_agent
from loadModel import VML
from airtest.core.api import *
from AirtestTools import AgentTouch, AgentInput
from MemoryLoad import checkp,config
from GetWindowTitle import get_window_titles
from PIL import Image
from ImageQueueManager import image_manager

# 获取窗口列表
window_list = get_window_titles()

print("请选择输入一个窗口标题或HWND：")
input_value = input()
while not input_value:
    input_value = input("未找到窗口，请重新输入一个窗口标题或HWND：")

# 确定要使用的窗口标题
Window = input_value
# 如果输入是数字，尝试作为HWND查找对应的标题
if input_value.isdigit():
    target_hwnd = int(input_value)
    for hwnd, title in window_list:
        if hwnd == target_hwnd:
            Window = title
            print(f"已通过HWND找到窗口：{title}")
            break

print("已找到窗口，请准备输入指令==========")



agent=create_agent(
    model=VML,
    tools=[AgentTouch, AgentInput],
    system_prompt="""你是一个拥有视觉的小助手，可以帮助我分析图像并实现点击操作，请记住“每次回答告诉我你的思考过程，以及调用了几次工具，每次传入的参数”。
    对于工具调用，请记住以下几点：
    1.调用AgentTouch时传递的参数：
       - x: 点击点的横坐标（float类型）
       - y: 点击点的纵坐标（float类型）
       - step: 当前图像编号（int类型）
       - timestamp: 时间戳（int类型），用于匹配文件名
       - times: 点击次数（可选，int类型）
    2.调用AgentInput时传递的参数：
       - input_text: 要输入的文本内容（string类型）
       - step: 当前图像编号（int类型）
       - timestamp: 时间戳（int类型），用于匹配文件名
    对于不同的窗口，请记住下面的一些操作流程：
    1.对于网易云音乐：播放音乐通过点击歌曲头像左侧的数字来播放
    2.对于qq音乐，播放音乐通过点击歌曲头像播放
    3.对于搜索操作，完整流程是：
       a.点击搜索框
       b.使用AgentInput工具输入搜索内容
       c.找到搜索按钮
       d.点击搜索按钮进行搜索
    """,
    checkpointer=checkp,
)

#并且告诉我你的思考过程，以及调用了几次工具，每次传入的参数
step=0
while True:
    try:
        # 通过窗口标题连接窗口
        connect_device(f"Windows:///?title_re={Window}*")
        window = device().app.top_window()  # 获取当前窗口
        break
    except Exception as e:
        print(f"连接窗口失败: {e}")
        input_value = input("请重新输入一个有效的窗口标题或HWND：")
        if not input_value:
            continue
        # 确定要使用的窗口标题
        Window = input_value
        # 如果输入是数字，尝试作为HWND查找对应的标题
        if input_value.isdigit():
            target_hwnd = int(input_value)
            for hwnd, title in window_list:
                if hwnd == target_hwnd:
                    Window = title
                    print(f"已通过HWND找到窗口：{title}")
                    break


while True:
    try:
        step=step+1
        Ins = input("请输入下一步指令：")
        window.set_focus()
        # 生成唯一的时间戳
        import time
        timestamp = int(time.time())
        # 生成文件名
        file_name = f"images{step}_{timestamp}.jpg"
        snapshot_path = f"./images/{file_name}"
        snapshot(snapshot_path)
        img = Image.open(snapshot_path)
        width, height = img.size
        #print(f"截图分辨率: {width}x{height}")
        messages = [
            {
                "role": "user",
                "content": [
                    {"image": snapshot_path},
                    {"text": f"{Ins}\n\n请记住，当你调用工具时，需要传递以下参数：\n- step: {step}\n- timestamp: {timestamp}"}]
            }]
        res = agent.invoke(
            {"messages": messages}
            , config
        )
        print(res['messages'][-1].content)
        # 添加到队列管理
        image_manager.add_image(file_name)
    except Exception as e:
        print(f"执行指令时出错: {e}")
        print("请重新输入指令或检查窗口状态。")
        # 减少step计数，避免截图文件序号跳跃
        step=step-1
        continue




"""sleep(2)
image = snapshot("./images/images02.jpg")
messages2 = [
{
    "role": "user",
    "content": [
    {"image": f"images/images02.jpg"},
    {"text": "请告诉我你第一步点击的坐标"}]
}]
res2=agent.invoke({"messages": messages2},config)
print(res2['messages'][-1].content)"""

#AI((496, 935)),,(97,490)，，(391, 45)，，(921, 420)
#AIR(663, 891),,(140, 463)，，(470, 45)，，(1225, 395)

"""
for step in agent.stream({"messages": messages}, stream_mode="values"):
    # 获取content内容
    content = step["messages"][-1].content
    text_fragments = []

    # 遍历content中的每个元素，兼容不同数据格式
    for item in content:
        # 情况1：元素是字典，尝试提取text键（容错处理）
        if isinstance(item, dict):
            # 优先取'text'，没有则取其他常见键，最后为空字符串
            text_fragments.append(item.get('text', item.get('content', item.get('value', ''))))


    # 拼接成完整文本并流式打印
    full_text = ''.join(text_fragments)
    print(full_text, end='', flush=True)"""