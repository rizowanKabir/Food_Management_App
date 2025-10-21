from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    peoples = [
              {"name":"Rizowan Kabir", "age":24},
              {"name":"Kabir", "age":24},
              {"name":"Shakil", "age":25},
              {"name":"Shagor", "age":23},
              {"name":"sobuj", "age":17}
    ]
    for people in peoples:
        print(people)


    return render(request, "index.html", context={"peoples":peoples})
def about(request):
    return render(request, "about.html")
def contact(request):
    return render(request, "contact.html")


def success_page(request):
    return HttpResponse("Hey i was did mistake & now i correct it")