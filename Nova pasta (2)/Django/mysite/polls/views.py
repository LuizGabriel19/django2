from django.http import HttpResponse


def index(request):
    return HttpResponse("<h1>Macarrão</h1>")

# http://127.0.0.1:8000/polls/outra
def outra(request):
    return HttpResponse("<h1>Outra página</h1>")