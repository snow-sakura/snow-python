# 安装 pip install opencv-python   安装完成之后 包名成为cv2

import cv2

'''
操作没有提示：
    pycharm  - file - settings -- project -- python interpreter 
    设置按钮 - show all -- 文件结构 - 把cv2的文件夹导入
'''
# 读出来把图片形成了三维数组的数据
image_data = cv2.imread('./image.png')
print(type(image_data))  # <class 'numpy.ndarray'>
# 数组类型的  结构和列表是类似的
# 二维列表
nums = [[1, 2, 3], [2, 3, 4], [3, 4, 5]]
# 获取第二个小列表中 下标为1的元素
print(nums[1][1])

# 数组中获取二位数据如何获取
import numpy as np
# 在10-20之间随机产生12个元素  分成3行4列  3行代表有3个小数组  4列代表每个小数组中有4个元素
arr = np.random.randint(10, 20, size=(3, 4))
print(arr)

# 第二个小数组中 下标为1的元素  arr[行下标y, 列下标x]
print(arr[1, 1])

# 查看数据的形状
print(image_data.shape)  # (222, 556, 3)  结果是三元组 代表数是3维的
# 第一个元素代表是大数组中有多少个小数组 行数
# 第二个元素代表的是小数组中有多个个元素  列数
# 第三个元素代表小数组中元素。他的内容的个数   --- 代表的是rgb值

# 怎么打乱数据
# 列表可以切片 -- 数组也可以
# (2, 121, 78, 197) (x1, y1, x2, y2) 宽和高都是76
# 定位到这块数据
slider = image_data[121:201, 2:82]
print(slider.shape)
# 显式一个这个数据  查看是不是图片
# cv2.imshow('slider_image', slider)  # （窗口名字, 窗口中显式图片)
# 等待关闭窗口
# cv2.waitKey(0)

# 打乱 使用的原理就是切片  80
data = slider[::8, ::8]  # 10*10
print(data.shape)
# cv2.imshow('slider_image', data)  # （窗口名字, 窗口中显式图片)
# 等待关闭窗口
# cv2.waitKey(0)

# 把打乱的数据重复  重复跟要替换的区域相同大小
# axis 为0 代表的是纵向方向
data = np.repeat(data, 8, axis=0)
# axis=1 代表重复的横向的
data = np.repeat(data, 8, axis=1)
print(data.shape)
image_data[121:201, 2:82] = data
# cv2.imshow('slider_image', image_data)  # （窗口名字, 窗口中显式图片)
# # # 等待关闭窗口
# cv2.waitKey(0)

# 识别图片的边缘  cv2.Canny 边缘检测   100和200是边缘阈值  可以自己测验  值越小边缘检测到的越多
bg_border = cv2.Canny(image_data, 100, 100)
fb_border = cv2.Canny(cv2.imread('./slider.png'), 100, 200)

# 把图片转化为灰色系
bg_pic = cv2.cvtColor(bg_border, cv2.COLOR_GRAY2RGB)
fb_pic = cv2.cvtColor(fb_border, cv2.COLOR_GRAY2RGB)
cv2.imshow('a', bg_pic)
cv2.imshow('b', fb_pic)
cv2.waitKey(0)

# 在背景图上找前景图的缺口  cv2.TM_CCOEFF_NORMED 计算归一化相关系数，得出的值越接近1，越相关  也就越接近
result = cv2.matchTemplate(bg_pic, fb_pic, cv2.TM_CCOEFF_NORMED)
# 寻找最优的匹配项  返回相关性最小值 相关性最大值 最小值位置 与最大值位置
min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
print(min_val, max_val,min_loc, max_loc)

# 正相关： 你增我增
# 负相关： 你增我减






