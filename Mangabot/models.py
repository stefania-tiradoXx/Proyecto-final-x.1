from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Manga(models.Model):
    name = models.CharField(max_length=100)  # Aumentado el límite, hay nombres largos
    synopsis = models.TextField()  # Cambiado Description por un término más anime/manga
    age_rating = models.PositiveIntegerField(help_text="Edad mínima recomendada") 
    cover_image = models.ImageField(upload_to="mangas/covers/", null=True, blank=True)
    views = models.PositiveIntegerField(default=0)  # Empieza en 0 vistas
    favorites_count = models.PositiveIntegerField(default=0)
    
    # RELACIÓN: Un manga puede tener muchos géneros y un género muchos mangas
    categories = models.ManyToManyField(Category, related_name="mangas")

    created_at = models.DateTimeField(auto_now_add=True)  # Útil para saber qué hay de nuevo

    def __str__(self):
        return self.name


class Chapter(models.Model):
    # RELACIÓN: Si se borra el manga, se borran sus capítulos (on_delete=models.CASCADE)
    # mangaka
    manga = models.ForeignKey(Manga, on_delete=models.CASCADE, related_name="chapters")
    title = models.CharField(max_length=150, blank=True)
    number = models.PositiveIntegerField()  # El número del capítulo
    content_file = models.FileField(upload_to="mangas/chapters/", null=True, blank=True) # Opcional si subes PDF/ZIP
    release_date = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['number']  # Los organiza automáticamente por orden de capítulo

    def __str__(self):
        return f"{self.manga.name} - Cap {self.number}: {self.title}"