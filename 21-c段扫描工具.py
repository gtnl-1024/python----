#简单的c段扫描工具
import requests

#设置扫描的网站
ip = "http://192.168.1."

print("开始扫描")

for i in range(1,1001):
    url = ip + str(i)#强制类型转换。因为ip是str型，所以需要强制类型转换，拼接一起
    try:
        #发送请求
        fangwe = requests.get(url,timeout=3)
        if fangwe.status_code == 200:
            print(f"[+]存户-状态码：{fangwe.status_code} | {url}")
        elif fangwe.status_code in (301,302):
            print(f"[-]跳转-状态吗：{fangwe.status_code} | {url}")
        else:
            print("[-]不知道出现了什么勾八错误")
    except:
        pass