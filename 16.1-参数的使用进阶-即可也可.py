import argparse

#================= 文件读取函数 =================
def readfile(filename):
    kong_list = []
    with open(filename,"r",encoding="utf-8") as f:
        for line in f.readlines():
            new_line = line.strip()
            if new_line:
                kong_list.append(new_line)
    return kong_list

#================= 命令行参数 =================
parser = argparse.ArgumentParser(description="既能单IP，也能批量文件")
parser.add_argument("-u", "--url", help="单个目标IP/URL")
parser.add_argument("-t", "--txt", help="批量目标文件 url.txt")
args = parser.parse_args()

target_list = []

# 用法1：-u 单个IP
if args.url:
    print("[+] 使用单个目标：", args.url)
    target_list.append(args.url)

# 用法2：-t 文件  ✅ 就在这里读取文件！！！
elif args.txt:
    print("[+] 使用批量文件：", args.txt)
    target_list = readfile(args.txt)  #调用读取文件的方法

else:
    print("[-] 请使用 -u 或 -t")
    exit()

#================= 最终结果 =================
print("\n[*] 最终扫描列表：")
for target in target_list:
    print("   ", target)