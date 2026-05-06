## 文件的上传和下载 - ssh 服务
import paramiko

try:
    ## 1、实例化一个 transport 对象
    transport = paramiko.Transport(('118.89.120.94', 22))

    ## 2、建立连接
    # transport.connect(username='ubuntu',password='wxh123456')
    # 使用私钥文件连接
    private_key = paramiko.RSAKey.from_private_key_file(r'D:\DevOps\Key\snow.pem')
    transport.connect(username='ubuntu', pkey=private_key)

    ## 3、上传文件
    sftp = paramiko.SFTPClient.from_transport(transport)

    # 使用正斜杠或单反斜杠的路径
    local_path = r'D:\sakura-project\snow-prject\snow-python\自动化测试常用模块\dir01\file_add.txt'
    remote_path = '/home/ubuntu/file_add1.txt'

    # 下载的目标文件路径（包含文件名）
    download_path = r'D:\sakura-project\snow-prject\snow-python\自动化测试常用模块\dir01\dir02\file_add_download.txt'

    print(f"开始上传文件：{local_path}")
    sftp.put(local_path, remote_path)
    print(f"文件上传成功：{remote_path}")

    ## 4、文件的下载
    print(f"开始下载文件：{remote_path}")
    sftp.get(remote_path,download_path)
    print(f"文件下载成功：{download_path}")

except FileNotFoundError as e:
    print(f"文件未找到：{e}")
except PermissionError as e:
    print(f"权限错误：{e}")
except paramiko.AuthenticationException as e:
    print(f"认证失败：{e}")
except Exception as e:
    print(f"文件上传或者下载失败：{e}")
finally:
    ## 5、关闭连接
    if 'transport' in locals():
        transport.close()
        print("连接已关闭")
