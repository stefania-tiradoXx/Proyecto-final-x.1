from django.urls import path
from .views import (
    MangaListView, 
    MangaDetailView, 
    MangaCreateView, 
    MangaUpdateView, 
    MangaDeleteView
)

urlpatterns = [
    # Ruta para el Catálogo (Listar)
    path('', MangaListView.as_view(), name='manga-list'),  # .as_view() transforma la clase en una función ejecutable por el servidor
    
    # Ruta para ver un Manga en específico (ej: /manga/5/)
    path('manga/<int:pk>/', MangaDetailView.as_view(), name='manga-detail'),  # <int:pk> captura el ID numérico (Primary Key) del manga
    
    # Ruta para crear un Manga
    path('manga/nuevo/', MangaCreateView.as_view(), name='manga-create'),  # No necesita PK porque el objeto aún no existe
    
    # Ruta para editar un Manga (ej: /manga/5/editar/)
    path('manga/<int:pk>/editar/', MangaUpdateView.as_view(), name='manga-update'),  # Usa el PK para saber cuál editar
    
    # Ruta para eliminar un Manga (ej: /manga/5/eliminar/)
    path('manga/<int:pk>/eliminar/', MangaDeleteView.as_view(), name='manga-delete'),  # Usa el PK para saber cuál borrar
]