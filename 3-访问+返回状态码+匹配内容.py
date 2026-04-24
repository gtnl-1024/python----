import requests #用来发起请求的库
import re #用来匹配内容的库

#先定义访问的地址

fangwendizhi = "http://www.baidu.com"

#发起访问---用get

fangwen = requests.get(fangwendizhi)

#创建一个变量去接收页面返回的值

fanhuineirong = fangwen.text

#做判断，判断内容中是否出现匹配词

if re.findall("root",fanhuineirong):#对返回内容fanhuineirong做一个匹配，看里面是否存在root的关键字段
    print("状态码：",fangwen.status.code)
    print("[+]漏洞存在")
else:
    print("[-]漏洞不存在")