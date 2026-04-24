#引入库
import requests
import argparse
import re

#从创建命令解析起，获取用户输入的ip
#创建对象，继承方法
yonghushurudeip = argparse.ArgumentParser()
#获取用户输入的ip
yonghushurudeip.add_argument("ip")
#将用户输入的ip赋值给一个变量
shurudeip = yonghushurudeip.parse_args()#提取传入的值赋予shurudeip

#定义地址
url = f"http://{shurudeip.ip}"

#判断漏洞
try:
    #访问地址，并设置超时时间
    fangwen = requests.get(url,timeout=3)
    #匹配内容
    if re.search("root",fangwen.text):
        print("[+]漏洞纯在")
    else:
        print("[-]漏洞不存在")
except requests.exceptions.ConnectionError:
    print("[-]目标链接失败")
except requests.exceptions.Timeout:
    print("[-]目标链接超时")
except Exception as e:
    print("[-]异常抛出")