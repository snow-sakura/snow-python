import yaml
import os

# # 获取当前脚本所在目录（即 PO 模式目录）
# yaml_dir = os.path.dirname(os.path.abspath(__file__))
# print(f"YAML 目录：{yaml_dir}")
#
# # 构建 YAML 文件的完整路径
# yaml_file = os.path.join(yaml_dir, 'data.yaml')
# print(f"YAML 文件：{yaml_file}")
#
# with open(yaml_file, 'r', encoding='utf-8') as f:
#     data = yaml.safe_load(f)
#     print(f"读取的数据：{data}")

def read_my_yaml(yaml_path):
    """读取 YAML 数据"""
    if not os.path.isfile(yaml_path):
        raise FileNotFoundError("文件路径不存在，请检查文件路径是否正确！{}".format(yaml_path))
    ## 安全地读取并解析 YAML 文件
    with open(yaml_path,'r',encoding='utf-8') as f:
        cfg = f.read()
    content = yaml.load(cfg, Loader=yaml.FullLoader)
    return content

def read_group_yaml(yaml_path):
    """读取 YAML 数据"""
    if not os.path.isfile(yaml_path):
        raise FileNotFoundError("文件路径不存在，请检查文件路径是否正确！{}".format(yaml_path))
    ## 安全地读取并解析 YAML 文件
    with open(yaml_path,'r',encoding='utf-8') as f:
        cfg = f.read()
    content = yaml.load_all(cfg, Loader=yaml.FullLoader)
    return content

def write_yaml(yaml_path,data):
    '''yaml写入封装'''
    # if not os.path.exists(yaml_path):
    #     raise FileNotFoundError("文件路径不存在，请检查文件路径是否正确！{}".format(yaml_path))
    if not isinstance(data,list):
        raise TypeError("数据类型错误，请输入列表类型数据：".format(data))
    with open(yaml_path,"w",encoding="utf-8") as f:
        yaml.dump(data=data,stream=f,allow_unicode=True)

def write_group_yaml(yaml_path,data):
    '''yaml写入封装'''
    # if not os.path.exists(yaml_path):
    #     raise FileNotFoundError("文件路径不存在，请检查文件路径是否正确！{}".format(yaml_path))
    if not isinstance(data,list):
        raise TypeError("数据类型错误，请输入列表类型数据：".format(data))
    with open(yaml_path,"w",encoding="utf-8") as f:
        yaml.dump_all(documents=data,stream=f,allow_unicode=True)


if __name__ == '__main__':
    yaml_path = r"D:\sakura-project\snow-prject\snow-python\TestFramework_po\Data\DataDriver\YamlDriver\project01_auto_test\data.yaml"
    print(read_my_yaml(yaml_path))
