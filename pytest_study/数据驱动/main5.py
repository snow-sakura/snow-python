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

def read_yaml(yaml_file='data.yaml'):
    """读取 YAML 文件内容

    Args:
        yaml_file: YAML 文件名（默认 data.yaml）或完整路径

    Returns:
        解析后的 YAML 内容

    Raises:
        FileNotFoundError: 文件不存在
        yaml.YAMLError: YAML 格式错误
    """
    try:
        # 如果传入的是相对路径，转换为相对于脚本目录的绝对路径
        if not os.path.isabs(yaml_file):
            yaml_dir = os.path.dirname(os.path.abspath(__file__))
            yaml_file = os.path.join(yaml_dir, yaml_file)

        # 检查文件是否存在
        if not os.path.isfile(yaml_file):
            raise FileNotFoundError(f"{yaml_file} 文件不存在")

        # 安全地读取并解析 YAML 文件
        with open(yaml_file, 'r', encoding='utf-8') as f:
            content = yaml.safe_load(f)
            return content if content is not None else {}

    except yaml.YAMLError as e:
        raise yaml.YAMLError(f"YAML 文件解析失败：{yaml_file}, 错误：{e}")
    except UnicodeDecodeError as e:
        raise UnicodeDecodeError(f"文件编码错误：{yaml_file}, 错误：{e.reason}")


# 调试代码：直接运行此文件时执行
if __name__ == '__main__':
    print("=" * 50)
    print("开始测试 read_yaml 函数")
    print("=" * 50)

    try:
        # 测试 1：使用默认参数
        print("\n[测试 1] 使用默认参数读取 data.yaml")
        result = read_yaml()
        print(f"✓ 读取成功！数据：{result}")
        print(f"✓ 数据条数：{len(result)}")

        # 测试 2：遍历数据
        print("\n[测试 2] 遍历测试数据")
        # 遍历 YAML 数据列表，打印每个用户的账号信息
        for i, item in enumerate(result, 1):
            print(f"  数据{i}: username={item.get('username')}, password={item.get('password')}")

        # 测试 3：使用完整路径
        print("\n[测试 3] 使用完整路径读取")
        full_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data.yaml')
        result2 = read_yaml(full_path)
        print(f"✓ 使用完整路径读取成功！数据条数：{len(result2)}")

        print("\n" + "=" * 50)
        print("所有测试通过！✓")
        print("=" * 50)

    except FileNotFoundError as e:
        print(f"\n❌ 错误：文件未找到 - {e}")
    except yaml.YAMLError as e:
        print(f"\n❌ 错误：YAML 解析失败 - {e}")
    except Exception as e:
        print(f"\n❌ 未知错误：{type(e).__name__} - {e}")
