import argparse
import requests
import sys#加上这个可以ctrl+c退出程序

#老样子，创建命令解析对象

mingling = argparse.ArgumentParser(description="c段扫描工具")#创建对象的同时，给这个对象做一个备注
#创建参数
mingling.add_argument("-c","--cidr",required=True,help="asdasdasd")
#获取对象
huoqu = mingling.parse_args()
#获取输入
ip = huoqu.cidr.strip()

#将用户输入的完整ip打撒，方便后面拼接，因为用户输入的是192.168.1.1，但是我们只需要192.168.1.拼接后面的值
#用判断就好了
if ip.count(".") >= 3:#意思就是ip中的.大于三个，也是看用户输入是否正确
    #按.分隔
    ips = ip.split(".")
    #在拼接前三段
    ipss = f"{ips[0]}.{ips[1]}.{ips[2]}."
    #print(ipss)#调试用的，无关紧要
else:
    ipss = ip

print(f"[*]开始扫描,自动识别c段：{ipss}")
print(f"[*]扫描范围：{ipss}1~{ipss}254\n")

#开始扫描方法：
try:
    for i in range(1,255):
        url = "http://" + ipss + str(i)
        try:
            fangwen = requests.get(url,timeout=1)
            if fangwen.status_code ==200:
                print(f"[+]存活，状态码：{fangwen.status_code} | 地址：{url}")
            elif fangwen.status_code in (301,302):
                print(f"[+]跳转，状态码：{fangwen.status_code} | 地址：{url}")
            elif fangwen.status_code ==404:
                print(f"[+]返回空，状态码：{fangwen.status_code} | 地址：{url}")
            elif fangwen.status_code in (501,599):
                print(f"[+]服务器报错，状态码：{fangwen.status_code} | 地址：{url}")
        except:
            continue
except KeyboardInterrupt:
    print("\n[-]退出成功，程序运行结束")
    sys.exit(0)
