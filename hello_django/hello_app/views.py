from django.shortcuts import render
# from django.http import HttpResponse
# Create your views here.
def print_hello(request):
    movie_data={'movies' : [
        { 
        'title'  :'Godfather',
        'year'   :'1990',
        'Summary':'Story of an under world king',
        'success':False
    },
    { 
        'title'  :'Titanic',
        'year'   :'2002',
        'Summary':'Story of beautiful love',
        'success':True
    },
    { 
        'title'  :'GodFish',
        'year'   :'1980',
        'Summary':'Story of marine creatures',
        'success':True
    },
    { 
        'title'  :'Jumanji',
        'year'   :'1999',
        'success':False
    },
    ]}
    return render(request,'hello.html',movie_data)
