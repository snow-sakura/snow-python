import yaml
from string import Template
import os

def yaml_template(yaml_path, template_data):
    """
    使用模板替换 YAML 文件中的变量
    """
    if not os.path.isfile(yaml_path):
        raise FileNotFoundError("文件路径不存在，请检查文件路径是否正确！{}".format(yaml_path))

    if not isinstance(template_data, dict):
        raise Exception("修改内容必须是字典：{}".format(template_data))

    ## 读取文本内容
    with open(yaml_path, 'r', encoding='utf-8') as f:
        cfg = f.read()
    content = Template(cfg).substitute(**template_data)
    return content
if __name__ == '__main__':
    yaml_path = r"./post_data.yaml"
    template_date = {
        "user": "user01",
        "psw": "psw01"
    }
    print(yaml_template(yaml_path,template_date))