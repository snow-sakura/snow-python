#Post请求文件上传接口
# Content-Type:multipart/form-data时即文件上传
import requests
url = 'https://httpbin.org/post'
f = {
    'file':open('../接口自动化/file.txt','rb')
}
req = requests.post(url,files=f)
print(req.json())
