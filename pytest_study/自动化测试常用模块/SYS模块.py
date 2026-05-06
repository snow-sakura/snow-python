## 系统模块
import sys

## sys.argv
for i in sys.argv:
    print("命令行中传进来的参数",i)
## sys.modules
print(sys.modules["os"])
## sys.exit()
# print("111")
# print("222")
# sys.exit("退出")
## sys.getdefaultencoding()
print(sys.getdefaultencoding())
## sys.setdefaultencoding()
# sys.setdefaultencoding("utf-8")
## sys.path
print(sys.path)
## sys.platform
print(sys.platform)

