import requests
import argparse

# ================== 文件读取 ==================
def readfile(file):
    lines = []
    with open(file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                lines.append(line)
    return lines

# ================== 命令行参数 ==================
parser = argparse.ArgumentParser(description="POST登录检测")
parser.add_argument("-u", "--url", help="单个地址")
parser.add_argument("-t", "--txt", help="批量文件")
args = parser.parse_args()

# ================== 目标列表 ==================
targets = []
if args.url:
    targets.append(args.url)
elif args.txt:
    targets = readfile(args.txt)
else:
    print("[-] 请用 -u 或 -t 指定目标")
    exit()

# ================== POST 数据 ==================
data = {
    "username": "admin",
    "password": "123456"
}

# ================== 批量检测 ==================
for url in targets:
    try:
        res = requests.post(url=url, data=data, timeout=3)

        # 根据返回内容判断登录结果
        if "登录成功" in res.text:
            print(f"[+] 成功：{url}")
        else:
            print(f"[-] 失败：{url}")

    except Exception as e:
        print(f"[-] 无法访问：{url}")