##print
# num = 1 +1
# print('1+1的打印结果是：{}'.format(num))
import logging

##logging
num = 1 + 1

# 1、创建一个日志收集器
logger = logging.getLogger(__name__)
# 2、日志打印设置
# logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logging.basicConfig(filename='config.log',filemode='w', level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
# 3、日志打印
logger.debug('1+1的打印结果是：{}'.format(num))
logger.info('1+1的打印结果是：{}'.format(num))
logger.warning('1+1的打印结果是：{}'.format(num))
logger.error('1+1的打印结果是：{}'.format(num))
logger.critical('1+1的打印结果是：{}'.format(num))