from django.urls import path
from .views import *

app_name = 'apps.comentario'

urlpatterns = [
    path('comentar/<int:id>/', ComentarArticuloView.as_view(), name='comentar_articulo'),
    path('listado_comentario/', ListadoComentario.as_view(), name='listado_comentario'),
    path('agregar_comentario/', AgregarComentarioView.as_view(), name='agregar_comentario'),
    path('comentario/<int:pk>/actualizar/', ComentarioUpdateView.as_view(), name='comentario_actualizar'),#Modificar un comentario
    path('eliminar_comentario/<int:pk>/', DeleteComentario.as_view(), name='eliminarComentario'),
]
