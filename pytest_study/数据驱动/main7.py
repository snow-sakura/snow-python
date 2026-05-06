## yaml文件的写入
import os
import yaml

list_data = [
    {"用户名":"user01","密码":"psw01"},
    {"用户名":"user02","密码":"psw02"},
    {"用户名":"user03","密码":"psw03"},
    {"用户名":"user04","密码":"psw04"},
    {"用户名":"user05","密码":"psw05"}
]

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
    yaml_path = "yaml_demo.yaml"
    write_group_yaml(yaml_path,list_data)