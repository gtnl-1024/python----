#post请求
import requests

url = "https://www.baidu.com"

#设置请求体
data = {
    "username":"admin",
    "password":"123456"
}

#发送post请求包
fangwen = requests.post(url=url,data=data,timeout=3)

print(f"状态码：{fangwen.status_code}")
print(f"内容：{fangwen.text}")