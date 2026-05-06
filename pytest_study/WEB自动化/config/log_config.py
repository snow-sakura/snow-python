"""
日志配置模块 - 配置测试日志输出
"""
import logging
import os
from datetime import datetime

class LogConfig:
    """日志配置类"""
    
    def __init__(self, log_dir=None, level=logging.INFO):
        """初始化日志配置
        
        Args:
            log_dir: 日志文件目录，默认为当前文件的 logs 目录
            level: 日志级别
        """
        if log_dir is None:
            log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
        
        # 确保日志目录存在
        os.makedirs(log_dir, exist_ok=True)
        
        self.log_dir = log_dir
        self.level = level
        self.logger = None
        self.log_file = None
    
    def create_logger(self, name="WebAutomation"):
        """创建日志记录器
        
        Args:
            name: 日志记录器名称
            
        Returns:
            logging.Logger: 配置好的日志记录器
        """
        # 创建 logger
        logger = logging.getLogger(name)
        logger.setLevel(self.level)
        
        # 清除已有的 handler
        logger.handlers.clear()
        
        # 创建 formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # 控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(self.level)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        
        # 文件处理器
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.log_file = os.path.join(self.log_dir, f"{name}_{timestamp}.log")
        
        file_handler = logging.FileHandler(self.log_file, encoding='utf-8')
        file_handler.setLevel(self.level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
        self.logger = logger
        
        logger.info("=" * 60)
        logger.info(f"日志系统初始化完成")
        logger.info(f"日志文件：{self.log_file}")
        logger.info("=" * 60)
        
        return logger
    
    def get_log_file(self):
        """获取当前日志文件路径"""
        return self.log_file

# 全局日志配置
_global_config = None
_global_logger = None

def init_logger(name="WebAutomation", level=logging.INFO):
    """初始化全局日志
    
    Args:
        name: 日志记录器名称
        level: 日志级别
        
    Returns:
        logging.Logger: 全局日志记录器
    """
    global _global_config, _global_logger
    
    _global_config = LogConfig(level=level)
    _global_logger = _global_config.create_logger(name)
    
    return _global_logger

def get_logger():
    """获取全局日志记录器"""
    global _global_logger
    
    if _global_logger is None:
        return init_logger()
    
    return _global_logger
