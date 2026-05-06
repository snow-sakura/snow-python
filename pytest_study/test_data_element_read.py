#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试 DataElement 读取测试数据
"""
from TestFramework_po.Base.baseData import DataElement

print("=" * 60)
print("测试 DataElement 读取测试数据 YAML")
print("=" * 60)

try:
    # 测试读取登录功能数据
    print("\n尝试读取：01 登录功能.yaml")
    data_element = DataElement('01 登录功能')
    print(f"✅ DataElement 创建成功")
    print(f"   yaml_name: {data_element.yaml_name}")
    print(f"   abs_path: {data_element.abs_path}")
    
    print("\n尝试获取数据...")
    test_data = data_element.get_element_data()
    print(f"✅ 数据读取成功")
    print(f"   数据类型：{type(test_data)}")
    
    if isinstance(test_data, dict):
        print(f"   顶层键：{list(test_data.keys())}")
        
        # 尝试获取测试用例列表
        if 'test_cases' in test_data or 'cases' in test_data:
            key = 'test_cases' if 'test_cases' in test_data else 'cases'
            cases = test_data[key]
            print(f"\n   找到 {len(cases)} 个测试用例")
            for i, case in enumerate(cases[:2]):
                print(f"   [{i}] {case}")
        else:
            # 直接就是列表
            for key, value in test_data.items():
                print(f"   {key}: {type(value)}")
    
    print("\n" + "=" * 60)
    print("✅ 测试通过！可以运行 pytest 了")
    print("=" * 60)
    
except Exception as e:
    print(f"\n❌ 测试失败：{e}")
    import traceback
    traceback.print_exc()
