"""
Configuración de URLs para el proyecto config.

La lista `urlpatterns` enruta URLs hacia vistas. Para más información ver:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Ejemplos:
Vistas basadas en funciones
    1. Agregar un import: from mi_app import views
    2. Agregar una URL a urlpatterns: path('', views.home, name='home')
Vistas basadas en clases
    1. Agregar un import: from otra_app.views import Home
    2. Agregar una URL a urlpatterns: path('', Home.as_view(), name='home')
Incluir otro archivo de URLs
    1. Importar la función include(): from django.urls import include, path
    2. Agregar una URL a urlpatterns: path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('catalogo.urls')),
    path('api/', include('lectura.urls')),
]
