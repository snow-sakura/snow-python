## 文件的新增
from shell_demo import popen_cmd
import shutil
import os

def file_add(file_path,file_name,opt=1,content=None):
    '''文件的新增'''
    cmd1 = file_path[:2]
    if opt == 1:
        popen_cmd('%s&cd %s&tpye null > %s'%(cmd1,file_path,file_name))
        print('无内容文件新增成功,文件名为：%s'%file_name)
    elif opt == 2:
        popen_cmd('%s&cd %s&echo %s > %s'%(cmd1,file_path,content,file_name))
        print('有内容文件新增成功,文件名为：%s'%file_name)

## 文件的复制
def file_copy(file_path,file_path_new):
    '''文件的复制'''
    try:
        file_path_new = shutil.copyfile(file_path,file_path_new)
        print('文件复制成功,文件名为：%s'%file_path_new)
        return file_path_new
    except Exception as e:
        print('文件复制失败：%s'%e)

## 文件的剪切
def file_cut(file_path,file_path_new):
    '''文件的剪切'''
    try:
        file_path_new = shutil.move(file_path,file_path_new)
        print('文件剪切成功,文件名为：%s'%file_path_new)
        return file_path_new
    except Exception as e:
        print('文件剪切失败：%s'%e)

## 文件的删除
def file_del(file_path):
    '''文件的删除'''
    for file in os.listdir(file_path):
        file_path_new = os.path.join(file_path,file)
        if os.path.isfile(file_path_new): # 判断是否是文件
            os.remove(file_path_new)
            print('文件删除成功,文件名为：%s'%file_path_new)
        elif os.path.isdir(file_path_new): # 判断是否是文件夹
            os.rmdir(file_path_new)
            print('文件夹删除成功,文件夹名为：%s'%file_path_new)


if __name__ == '__main__':
    # file_cut(r'D:\\sakura-project\\snow-prject\\snow-python\\自动化测试常用模块\\file_add.txt',
    #           'D:\\sakura-project\\snow-prject\\snow-python\\自动化测试常用模块\\dir01\\dir03\\file_add.txt')
    file_del(r'D:\\sakura-project\\snow-prject\\snow-python\\自动化测试常用模块\\dir01\\dir03')