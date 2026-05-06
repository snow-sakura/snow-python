from PIL import Image  # 来处理图片的库
import ddddocr
# 加载一下要处理的图片
image = Image.open('./image.png')
print(image)
'''
RGBA
    r -- 红色亮度
    G -- 绿色
    B -- 蓝色
    每个色值是从0-255的
    A 代表的是透明度  0-1  0是完全透明  1完全不透明

图片是三维数据的，图片是由像素组成的 
像素是位置及其对应的颜色值
比如图片  556*222 
556代表横向是有556个像素 
222代表纵向 
    有222个的556
[[[r,g,b], [], [], []]
[[], [], [], []]]
...
222行
'''
# 截取图片
# box = (left, upper, right, lower)  左上角0 115   宽高都是76  右下角
crop_image = image.crop(box=(2, 121, 78, 197))
crop_image.save('./slider.png')

with open('./slider.png', 'rb') as file:
    small_data = file.read()

with open('./image.png', 'rb') as file:
    big_data = file.read()

# 使用ddddocr 定位滑块在背景图的位置
docr = ddddocr.DdddOcr(show_ad=False)
# 获取位置的方式
# simple_target 简洁匹配
res = docr.slide_match(target_bytes=small_data, background_bytes=big_data, simple_target=True)
print(res)
