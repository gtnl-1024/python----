#目录扫描工具-实现案例
import requests
import re

#创建一个目标网站
mubiao_url = "https://www.baidu.com"
#创建字典
dir_dict = [
    "/admin",
    "/login",
    "/backup",
    "/config",
    "/robots.txt",
    "/phpinfo.php",
    "/test"
]

#设置请求头

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0 Safari/537.36"
}

#定义目录扫描函数
def dir_scan(path):
    jieheyiqilai = mubiao_url + path
    try:
        #发起get请求
        fangwen = requests.get(
            url = jieheyiqilai,
            headers=headers,
            timeout=3,
            allow_redirects=False
        )
    #创建判断
        if fangwen.status_code == 200:
            print(f"[+ 存在]状态码：{fangwen.status_code} | {jieheyiqilai}")
        elif fangwen.status_code == 403:
            print(f"[- 禁止访问]状态码：{fangwen.status_code} | {jieheyiqilai}")
        elif fangwen.status_code == 301 or fangwen.status_code == 302:
            print(f"[- 跳转]状态码：{fangwen.status_code} | {jieheyiqilai}")
        elif fangwen.status_code == 404:
            print(f"[- 404没有文件] {fangwen.status_code} | {jieheyiqilai}")

     # 请求超时
    except requests.exceptions.Timeout:
        print(f"[-] 请求超时 | {jieheyiqilai}")

    # 其他所有错误
    except Exception as e:
        print(f"[-] 未知错误 | {jieheyiqilai}")

if __name__ == "__main__":
    print("开始扫描目录")
    for path in dir_dict:
        dir_scan(path)
    print("\n[*]扫描完成")
