import requests
import os
#timeout超时时间
resp = requests.get("https://jsonplaceholder.typicode.com/todos/1", timeout=10)

print(resp.status_code) #状态码
print(type(resp.text)) #类型
data = resp.json() #json数据,相当于把json数据转换为python数据loads
print(type(data)) #类型 dict
print(data) #数据 
print(data["title"]) #标题 
#resp.txt和resp.json()的区别是，resp.txt返回的是字符串，resp.json()返回的是字典


resp = requests.get("https://jsonplaceholder.typicode.com/todos/1", 
                    #params参数
                    params = {"userID":1,"completed":"true"},               
                    timeout=10,
                    )
print(resp.url)
items = resp.json()
print(type(items),len(items))


#出错怎么办
try:
    resp = requests.get("https://jsonplaceholder.typicode.com/todos/99999", timeout=10)
    print(resp.status_code)
    #主动抛出异常
    resp.raise_for_status()
    print("成功")
except requests.exceptions.HTTPError as e:
    print("HTTP 错误:", e)
except requests.exceptions.Timeout:
    print("超时了")
except requests.exceptions.RequestException as e:
    print("网络层面出错:", e)


#APIkey的安全保存
key = os.getenv("MY_API_KEY")
print(key)
print(key is None)
