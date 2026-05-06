import logging

## 1、创建一个日志收集器-日志对象
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
## 2、创建文件处理器
handler = logging.FileHandler('log.log', encoding='utf-8')
handler.setLevel(logging.WARNING) #为文件处理器设置日志级别
formater = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s') # 为文件处理器设置日志格式
handler.setFormatter(formater) # 添加到文件处理器中
## 3、创建控制台处理器
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.ERROR)
console_handler.setFormatter(formater)
## 4、将文件处理器添加到日志收集器中
logger.addHandler(handler)
logger.addHandler(console_handler)
## 5、日志打印
logger.debug('start log print debug')
logger.info('start log print info')
logger.warning('start log print warning')
logger.error('start log print error')
try:
    a = 1/0
    print(a)
except Exception as e:
    logger.error('分母不能为0:{}'.format(e),exc_info=True)
logger.info('结束打印')