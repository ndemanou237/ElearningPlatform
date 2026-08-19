from django.db import models
from django.template.defaultfilters import slugify
from django.contrib.auth.models import User

class Niveau(models.Model):
    nom = models.CharField(max_length=100)
    slug = models.SlugField(null=True, blank=True)
    description = models.TextField()

    def __str__(self):
        return self.nom

    def save(self, *args, **kwargs):
        self.slug = slugify(self.nom)
        super().save(*args, **kwargs)

class Matiere(models.Model):
    matiere_id = models.CharField(unique=True, max_length=50)
    nom = models.CharField(max_length=100)
    slug = models.SlugField(null=True, blank=True)
    niveau = models.ForeignKey(Niveau, on_delete=models.CASCADE, related_name='matiere')
    image = models.ImageField(upload_to='matiere', blank=True)
    description = models.TextField(max_length=500)

    def __str__(self):
            return self.nom
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.nom)
        super().save(*args, **kwargs)

class Lesson(models.Model):
    lesson_id = models.CharField(unique=True, max_length=50)
    niveau = models.ForeignKey(Niveau, on_delete=models.CASCADE)
    creer_par = models.ForeignKey(User, on_delete=models.CASCADE)  
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE, related_name='lesson')
    nom = models.CharField(max_length=100)
    slug = models.SlugField(null=True, blank=True)
    position = models.PositiveSmallIntegerField(verbose_name='chapitre no')
    video = models.FileField(upload_to='video', null=True, blank=True, verbose_name='cours en video')
    fpe = models.FileField(upload_to='FPE', null=True, blank=True, verbose_name='fiche de preparation')
    pdf = models.FileField(upload_to='PDF', null=True, blank=True, verbose_name='cours en pdf') 

    class Meta:
         ordering = ['position']

    def __str__(self):
            return self.nom
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.nom)
        super().save(*args, **kwargs) 