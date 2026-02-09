from django.shortcuts import render;
def Wishes(request):
	return render(request,'FirstApp/Wishes.html')


from django.shortcuts import render;
def hello(request):
	return render(request,'FirstApp/hello.html')