from django.http import HttpResponse
from django.shortcuts import render



def home(request):
    # return  HttpResponse("I am sending my first response")
    return render(request, "home.html")

def person(request):
    data={
    'name':"Evaan",
    'course':"Python with GenAi",
    'age':28,
    'contact':[987654321, 70653210]
    }
    return render(request,"person.html",{'person':data})