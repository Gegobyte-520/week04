print("==校园点餐搭子(购物车版)==")
print("今日共5道菜:")
menu={
    1:{"name":"素菜饭","price":8,"kind":"素"},
    2:{"name":"校园套餐","price":10,"kind":"套餐"},
    3:{"name":"鸡腿饭","price":12,"kind":"荤"},
    4:{"name":"番茄鸡蛋面","price":9,"kind":"面"},
    5:{"name":"紫菜蛋花汤","price":3,"kind":"汤"},
}
fenshu={
    1:{"danfen":0},
    2:{"danfen":0},
    3:{"danfen":0},
    4:{"danfen":0},
    5:{"danfen":0},
}
c=0
d=0
e=0
for i in range(1,6):
    space=(5-len(menu[i]["name"]))*2*" "
    space2=(2-len(str(menu[i]["price"])))*" "
    print(f"{i} | {menu[i]["name"]}{space}| {menu[i]["price"]}元{space2}| {menu[i]["kind"]}")
while True:
    a=input("输入编号点菜(直接回车结账):")
    if a=="":
        print("订单明细(同一道菜已合并:)")
        for i in range(1,6):
            if fenshu[i]["danfen"]!=0:
                 c=c+1
                 space=(5-len(menu[i]["name"]))*2*" "
                 space2=(2-len(str(fenshu[i]["danfen"])))*" "
                 print(f"{i} | {menu[i]["name"]}{space}| {fenshu[i]["danfen"]}份| {fenshu[i]["danfen"]*menu[i]["price"]}元")
        break
    a=int(a)    
    b=int(input("份数(正整数):"))
    fenshu[a]["danfen"]=fenshu[a]["danfen"]+b
    print(f"{menu[a]["name"]}又加了{b}份,这份菜现在共{fenshu[a]["danfen"]}份")
print("=====================")
for i in range(1,6):
    if fenshu[i]["danfen"]!=0:
        d=d+fenshu[i]["danfen"]
        e=e+fenshu[i]["danfen"]*menu[i]["price"]
print(f"共{c}种菜,{d}份,合计{e}元")
print("涉及类别:",end="")
for i in range(1,6):
    if fenshu[i]["danfen"]!=0:
        print(f"['{menu[i]["kind"]}']",end="")
print(f",共{c}类")
print(f"超出预算{e-20}元")
                     

