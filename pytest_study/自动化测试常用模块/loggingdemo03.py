import os
import yaml
import logging

## 从yaml文件中读取数据
def read_yaml(yaml_path):
    '''读取yaml文件内容realPath:文件的真实绝对路径'''
    if not os.path.exists(yaml_path):
        raise FileNotFoundError("文件路径不存在，请检查路径是否正确:%s" %yaml_path)
    real_path = os.path.join(os.path.dirname(__file__), yaml_path)
    with open(real_path, 'r', encoding='utf-8') as f:
        content = f.read()
    content = yaml.load(content, Loader=yaml.FullLoader)
    return content

config_data = read_yaml("./config.yaml")['log']


## 1、创建一个日志收集器-日志对象
logger = logging.getLogger(__name__)
logger.setLevel(config_data['level'])
## 2、创建文件处理器
handler = logging.FileHandler('log.log', encoding='utf-8')
handler.setLevel(config_data['file_handler_level']) #为文件处理器设置日志级别
formater = logging.Formatter(config_data["formatter"]) # 为文件处理器设置日志格式
handler.setFormatter(formater) # 添加到文件处理器中
## 3、创建控制台处理器
console_handler = logging.StreamHandler()
console_handler.setLevel(config_data['stream_handler_level'])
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


#
# if __name__ == '__main__':
#     print(read_yaml("./config.yaml"))