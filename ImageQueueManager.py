import os
import time
from collections import deque

class ImageQueueManager:
    def __init__(self, max_size=50, image_dir="./images"):
        """初始化图片队列管理器
        参数:
        max_size: 最大图片数量
        image_dir: 图片存储目录
        """
        self.max_size = max_size
        self.image_dir = image_dir
        self.queue = deque()
        self._load_existing_images()
    
    def _load_existing_images(self):
        """加载现有图片到队列中"""
        if not os.path.exists(self.image_dir):
            os.makedirs(self.image_dir)
        
        # 获取目录下所有图片文件
        image_files = []
        for file in os.listdir(self.image_dir):
            if file.endswith(('.jpg', '.jpeg', '.png', '.bmp')):
                file_path = os.path.join(self.image_dir, file)
                # 获取文件的创建时间
                create_time = os.path.getctime(file_path)
                image_files.append((create_time, file))
        
        # 按创建时间排序，最早的在前
        image_files.sort(key=lambda x: x[0])
        
        # 加载到队列中
        for _, file in image_files:
            self.queue.append(file)
        
        # 如果现有图片超过最大数量，删除多余的
        self._trim_queue()
    
    def _trim_queue(self):
        """修剪队列，确保不超过最大数量"""
        while len(self.queue) > self.max_size:
            # 删除最早的图片
            oldest_file = self.queue.popleft()
            file_path = os.path.join(self.image_dir, oldest_file)
            if os.path.exists(file_path):
                os.remove(file_path)
                print(f"删除旧图片: {oldest_file}")
    
    def add_image(self, file_name):
        """添加新图片到队列
        参数:
        file_name: 图片文件名
        """
        # 添加到队列末尾
        self.queue.append(file_name)
        # 修剪队列
        self._trim_queue()
    
    def get_next_filename(self, step):
        """获取下一个图片文件名
        参数:
        step: 当前步骤编号
        返回:
        唯一的图片文件名
        """
        timestamp = int(time.time())
        file_name = f"images{step}_{timestamp}.jpg"
        return file_name

# 创建全局实例
image_manager = ImageQueueManager()
