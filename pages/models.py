from django.db import models


class GalleryImage(models.Model):
    title = models.CharField("titre", max_length=120)
    image = models.ImageField("image", upload_to="gallery/")
    alt_text = models.CharField("description alternative", max_length=180, blank=True)
    created_at = models.DateTimeField("date d'ajout", auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-pk"]
        verbose_name = "image de la galerie"
        verbose_name_plural = "images de la galerie"

    def __str__(self):
        return self.title
