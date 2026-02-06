from django.shortcuts import render
from .models import Login
#from django.http import HttpResponse
from .forms import LoginForm

def login(request):
    if request.method == 'POST':
        data = LoginForm(request.POST)  #bygeb kol l data 
        if data.is_valid():
            data.save()
    return render(request, 'pages/login.html',{'loginform': LoginForm})
    
    

#def login(request):
 #   username = request.POST.get('username') #dh l key bta3 l username fl form fl html
  #  password = request.POST.get('password') #dh l key bta3 l password fl form fl html
   # data = Login(username=username,password=password)#kda bwdeha ll models
    #data.save()#bsyvha fl models
    #return render(request, 'pages/login.html',{'loginform': LoginForm})


#def login(request):
  #  username = request.POST.get('username') #get key in login.html
   # password = request.POST.get('password')
    #data = Login(username = username, password = password) #awl username bta3 l login fl models 
    #wl tany elvariable eli a5dto mn l user (request.POST.get('username'))
    #data.save() #save to database
    #print(username,password)
    #return render(request, 'pages/login.html', {'username': username, 'password': password})

def index(request):
    return render(request, 'pages/index.html',{'name1' :  'ahmed', 'name2':'abdelrahman',
                                            'name3':'', 'space':4566643})#kda brg3 template html
   # return HttpResponse('hello world') #context {'key':'value'} bktb kol l keys 
   # eli hst3mlha fl template dh
#kda k2ny b2olo lw nadeet 3l function de
#  raga3 l response dh

def Dashboard(request):
    return render(request,'pages/ResponsiveDashboard.html')
    #return HttpResponse('test')

def Animation(request):
    return render(request,'pages/animation.html')

def Website(request):
    return render(request,'pages/website.html')

def Cruds(request):
    return render(request,'pages/cruds.html')

def MyProjects(request):
    return render(request, 'pages/MyProjects.html')


# Create your views here.
