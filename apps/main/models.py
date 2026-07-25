from django.db import models

# Create your models here.
class Site_settings(models.Model):
    name_site = models.CharField(max_length=100)
    text_site = models.TextField()
    text_2_site = models.TextField()
    text_3_site = models.TextField()
    
    def __str__(self):
        return self.name_site
    
