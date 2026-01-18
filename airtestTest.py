from airtest.core.api import *

connect_device("Windows:///?title_re=红玫瑰 - 陈奕迅*")
image = snapshot("./images/images01.jpg")
print(image)