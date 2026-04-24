import requests

#目标地址
mubiaodizhi = "http://www.baidu.com"

#使用get请求

getqingqiu = requests.get(mubiaodizhi)

#打印响应内容
print(getqingqiu.text)
#状态码
print("状态码：",getqingqiu.status_code)
