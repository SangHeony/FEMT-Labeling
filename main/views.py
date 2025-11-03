from django.shortcuts import render
from django.templatetags.static import static
# Create your views here.


from django.http import HttpResponse

def index(request):
    return render(request, 'main/index.html')


def index2(request):
    imageLink:str = static('sample.png')

    context = {
    'image': imageLink,
    }

    return render(request, 'main/index2.html', context)