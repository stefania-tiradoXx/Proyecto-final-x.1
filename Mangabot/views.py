from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Manga

# ==========================================
# R - READ (LISTAR TODOS LOS MANGAS)
# ==========================================
class MangaListView(ListView):
    model = Manga  # Con qué modelo de la base de datos trabaja esta vista
    template_name = 'mangas/manga_list.html'  # El archivo HTML que va a renderizar
    context_object_name = 'mangas'  # El nombre de la variable que usarás en el HTML para el bucle for
    queryset = Manga.objects.order_by('-created_at')  # Modifica la consulta para ordenar por los más recientes

# ==========================================
# R - READ (VER DETALLE DE UN MANGA)
# ==========================================
class MangaDetailView(DetailView):
    model = Manga  # Busca automáticamente el registro usando el ID/PK de la URL
    template_name = 'mangas/manga_detail.html'  # HTML para mostrar la información detallada
    context_object_name = 'manga'  # Nombre de la variable del objeto en el HTML

# ==========================================
# C - CREATE (SUBIR UN NUEVO MANGA)
# ==========================================
class MangaCreateView(CreateView):
    model = Manga  # Modelo donde se va a insertar el nuevo registro
    template_name = 'mangas/manga_form.html'  # HTML que contiene el formulario
    fields = ['name', 'synopsis', 'age_rating', 'cover_image', 'categories']  # Campos del modelo que aparecerán en el formulario
    success_url = reverse_lazy('manga-list')  # Redirecciona al catálogo si el formulario es válido y se guarda

# ==========================================
# U - UPDATE (EDITAR UN MANGA EXISTENTE)
# ==========================================
class MangaUpdateView(UpdateView):
    model = Manga  # Identifica qué manga editar mediante el ID/PK de la URL
    template_name = 'mangas/manga_form.html'  # Reutiliza el mismo HTML de creación (buena práctica)
    fields = ['name', 'synopsis', 'age_rating', 'cover_image', 'categories']  # Campos que se permiten editar
    success_url = reverse_lazy('manga-list')  # Redirecciona al catálogo tras guardar los cambios

# ==========================================
# D - DELETE (BORRAR UN MANGA)
# ==========================================
class MangaDeleteView(DeleteView):
    model = Manga  # Identifica qué manga eliminar mediante el ID/PK de la URL
    template_name = 'mangas/manga_confirm_delete.html'  # HTML que pregunta "¿Estás seguro de que deseas borrar este manga?"
    success_url = reverse_lazy('manga-list')  # Redirecciona al catálogo tras confirmar la eliminación



    # ==========================================
# AUTH - REGISTRO DE USUARIOS
# ==========================================
def registro_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            # commit=False guarda el objeto en memoria pero aún no en la base de datos
            user = form.save(commit=False)
            
            # Obtenemos la contraseña limpia y la encriptamos de forma segura
            password = form.cleaned_data.get('password')
            user.set_password(password)
            
            # Ahora sí guardamos en la base de datos
            user.save()
            
            # Iniciamos sesión automáticamente
            login(request, user)
            
            # Redirigimos al login, tal como solicitaste 
            # (Nota de desarrollador: usualmente tras un auto-login se redirige a 'manga-list', 
            # pero he respetado tu instrucción estricta de redirigir al login).
            return redirect('login') 
    else:
        # Si la petición es GET, enviamos un formulario vacío
        form = RegistroForm()
        
    return render(request, 'auth/registro.html', {'form': form})