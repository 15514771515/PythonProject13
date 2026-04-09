from django.shortcuts import render
from django.http import HttpResponse
from app1.models import *
# Create your views here.
def login(request):
    if request.method=='GET':
        return render(request,'qd.html')
    user1=request.POST.get("user")
    password1=request.POST.get("password")
    password2=UserInfo.objects.filter(user_id=user1).first()
    if password2==None:
        return render(request,'qd.html',{'msg':'账号或密码错误'})
    elif password1=="" or user1=="":
        i="账号或密码不萌为空"
        return render(request,"qd.html",{'msg':i})

    else:
        print(password1)
        return HttpResponse("登录成功")
def res(request):
    if request.method=='GET':
        return render(request,'res.html')
    name_input=request.POST.get("name")
    user_input=request.POST.get("user")
    password_input1=request.POST.get("password1")
    password_input2=request.POST.get("password2")
    if password_input1!=password_input2:
        return render(request,'res.html',{'msg':'输入密码不一致'})
    elif password_input1=="" or user_input=="":
        return render(request,'res.html',{'msg':'密码不能为空'})
    else:
        if UserInfo.objects.filter(user_id=user_input).exists():
            return render(request,'res.html',{'msg':'账号已经存在'})
        elif user_input=='':
            return render(request,'res.html',{'msg':'账号不能为空'})
        else:
            UserInfo.objects.create(name=name_input,user_id=user_input,password=password_input2)
            return HttpResponse(f"<h1><strong>注册成功{name_input},{user_input}</strong></h1>")