from django.shortcuts import render
import urllib.request
import json
import ssl
import certifi
from http import HTTPStatus
from urllib.error import HTTPError, URLError

# Create your views here.
def index(request):
    try:
        if request.method == 'POST':
            pokemon = request.POST['pokemon'].lower()
            pokemon = pokemon.replace(" ", "%20")
            url_pokeapi = urllib.request.Request(f' https://pokeapi.co/api/v2/pokemon/{pokemon}')
            url_pokeapi.add_header('User-Agent', 'charmander')

            context = ssl.create_default_context(cafile=certifi.where())
            source = urllib.request.urlopen(url_pokeapi, context=context).read()
            list_of_data = json.loads(source)

            #ajuste de unidades
            height_obtained=(float(list_of_data['height'])*0.1)
            height_obtained=round(height_obtained, 2)
            weight_obtained=(float(list_of_data['weight'])*0.1)
            weight_obtained=round(weight_obtained, 2)

            data = {
                "number": str(list_of_data['id']),
                "name": str(list_of_data['name']),
                "height": str(height_obtained) + "m",
                "weight": str(weight_obtained) + "kg",
                "sprite": str(list_of_data['sprites']['front_default']),
            }

            print(data)
        else:
            data = {}

        return render(request, 'main/index.html', data)
    except HTTPError as e:
        if e.code == 404:
            return render(request, 'main/404.html')