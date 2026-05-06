import subprocess
import os
import io

def popen_cmd(cmd,buffering=-1):
    """
    执行shell命令
    :param cmd:
    :return:
    """
    if not isinstance(cmd, str):
        raise TypeError('cmd must be a string')
    if buffering == 0 or buffering is None:
        raise ValueError('buffering must be a positive integer')
    proc = subprocess.Popen(cmd,bufsize=buffering,shell=True,stdout=subprocess.PIPE)
    print("cmd命令执行成功，{}".format(cmd))
    return io.TextIOWrapper(proc.stdout)  ## 标准流输出封装成文本流

if __name__ == '__main__':
    res = popen_cmd("dir").read()
    print(res)