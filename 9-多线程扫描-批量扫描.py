#引入必要库
import requests
import argparse
import re
import threading

#定义扫描方法
def scan(ip):
    url = f"http://{ip}"
    try:
        fangwen = requests.get(url,timeout=3)
        if re.search("root",fangwan.text):
            print("[+]漏洞存在")
        else:
            print("[-]漏洞不存在")
    except:
        print(f"[-]{ip}链接失败")

#主程序
if __name__ == "__main__":
    ip_list=[#创建扫描的ip列表
        "192.167.1.3",
        "127.0.0.1",
    ]


#批量扫描循环---for
    for ip in ip_list:
        t = threading.Thread(target=scan,args=(ip,))
        t.start()