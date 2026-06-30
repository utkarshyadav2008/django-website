from django.http import HttpResponse
from django.shortcuts import render



def home(request):
    return render(request, 'home.html')

def roadster(request):
	parameter = {'product' : 'Supercars' , 'place' : 'Uttar pradesh'}
	return render(request, 'roadster.html',parameter)

def cyberster(request):
	parameter = {'product' : 'Supercars' , 'place' : 'Uttar pradesh'}
	return render(request , 'cyberster.html',parameter)

    
def about(request):
    return HttpResponse('''
    <h1> I am utkarsh </h1> \n
    <h1> just learning ....</h1>
     \n
    <a href = '/' >back</a>''' )
    
