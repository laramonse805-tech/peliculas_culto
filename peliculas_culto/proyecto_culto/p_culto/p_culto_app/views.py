from django.shortcuts import render

from django.shortcuts import render

# 1. Vista Inicio
def inicio(request):
    contexto = {
        "titulo_pagina": "Bienvenido a Proyecto Culto",
        "descripcion": "Espacio dedicado al cine de culto y clásicos memorables."
    }
    return render(request, "p_culto_app/inicio.html", contexto)

# 2. Vista Catálogo
def catalogo(request):
    contexto = {
        "peliculas": [
            {
                "id": 1,
                "titulo": "El silencio de los corderos",
                "anio": 1991,
                "director": "Jonathan Demme",
                "genero": "Crimen, Drama, Thriller psicológico",
                "descripcion": "Una joven agente del FBI busca la ayuda de un brillante psiquiatra y asesino en serie encarcelado para atrapar a otro asesino."
            },
            {
                "id": 2,
                "titulo": "Psicosis",
                "anio": 1960,
                "director": "Alfred Hitchcock",
                "genero": "Terror, Misterio, Thriller",
                "descripcion": "Una secretaria en fuga se hospeda en un remoto motel administrado por un joven perturbado dominado por su madre."
            },
            {
                "id": 3,
                "titulo": "E.T., el extraterrestre",
                "anio": 1982,
                "director": "Steven Spielberg",
                "genero": "Ciencia ficción, Aventura, Familiar",
                "descripcion": "Un niño entabla amistad con un amigable extraterrestre varado en la Tierra y lo ayuda a regresar a su hogar."
            },
            {
                "id": 4,
                "titulo": "El club de la pelea",
                "anio": 1999,
                "director": "David Fincher",
                "genero": "Drama, Thriller psicológico",
                "descripcion": "Un hombre insomnio y un carismático vendedor de jabón forman un club clandestino que evoluciona hacia algo mucho más grande."
            }
        ]
    }
    return render(request, "p_culto_app/catalogo.html", contexto)

# 3. Vista Colección
def coleccion(request):
    contexto = {
        "colecciones": [
            {
                "titulo": "Clásicos del Cine y Suspensos",
                "detalle": "Selección de obras maestras que marcaron la historia del cine."
            }
        ]
    }
    return render(request, "p_culto_app/coleccion.html", contexto)

# 4. Vista Nosotros
def nosotros(request):
    contexto = {
        "nosotros": {
            "historia": "Proyecto Culto es un espacio dedicado a recopilar y difundir las mejores obras cinematográficas y de culto.",
            "mision": "Promover la apreciación cinematográfica compartiendo información detallada sobre grandes clásicos."
        }
    }
    return render(request, "p_culto_app/nosotros.html", contexto)