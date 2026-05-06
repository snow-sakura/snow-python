#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
学生管理系统 - 快速启动脚本
自动处理 chromedriver 等驱动文件的命名和权限问题
"""
import os
import sys
import stat

def fix_driver_files():
    """修复驱动文件的命名和权限"""
    # 获取 Driver 目录路径
    script_dir = os.path.dirname(os.path.abspath(__file__))
    driver_dir = os.path.join(script_dir, 'TestFramework_po', 'Driver')
    
    print("=" * 60)
    print("正在检查驱动文件...")
    print("=" * 60)
    print(f"Driver 目录：{driver_dir}\n")
    
    if not os.path.exists(driver_dir):
        print(f"❌ Driver 目录不存在：{driver_dir}")
        return False
    
    # 需要处理的文件映射
    files = {
        'chromedriver.exe': 'chromedriver',
        'geckodriver.exe': 'geckodriver',
        'msedgedriver.exe': 'msedgedriver'
    }
    
    fixed = False
    for old_name, new_name in files.items():
        old_path = os.path.join(driver_dir, old_name)
        new_path = os.path.join(driver_dir, new_name)
        
        if os.path.exists(old_path):
            # 重命名文件
            if os.path.exists(new_path):
                print(f"✅ {new_name} 已存在")
            else:
                os.rename(old_path, new_path)
                print(f"✅ 重命名：{old_name} -> {new_name}")
                fixed = True
            
            # 添加执行权限
            file_stat = os.stat(new_path)
            os.chmod(new_path, file_stat.st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
            print(f"✅ 已添加执行权限：{new_name}")
        else:
            print(f"ℹ️  文件不存在：{old_name}")
    
    print("\n" + "=" * 60)
    if fixed:
        print("✅ 驱动文件修复完成！现在可以运行测试了")
    else:
        print("✅ 驱动文件已经是正确的格式")
    print("=" * 60 + "\n")
    
    return True

if __name__ == '__main__':
    fix_driver_files()
    
    # 提示用户如何运行
    print("运行方式：")
    print("  1. 运行 Web 测试：python TestFramework_po/PageObject/p02_web_gjxt/web_login_page.py")
    print("  2. 运行学生管理系统：python student_management/main.py")
    print()
