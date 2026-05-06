import yaml
import os


def read_my_yaml(yaml_path):
    ## 获取当前脚本所在目录
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # 构建相对于脚本的完整路径
    full_path = os.path.join(current_dir, yaml_path)
    print(f"读取 YAML 文件：{full_path}")
    """读取 YAML 数据"""
    if not os.path.isfile(full_path):
        raise FileNotFoundError("文件路径不存在，请检查文件路径是否正确！{}".format(full_path))
    ## 安全地读取并解析 YAML 文件
    with open(full_path,'r',encoding='utf-8') as f:
        cfg = f.read()
    content = yaml.load(cfg, Loader=yaml.FullLoader)
    return content
