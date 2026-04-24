import base64

#命令转base64
cmd = "whoami"
#编码
bianma = base64.b64encode(cmd.encode()).decode()
#打印
print(bianma)
