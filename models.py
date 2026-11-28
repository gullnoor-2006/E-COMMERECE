from django.db import models
class Product(models.Model):
    name=models.CharField(max_length=100)
    category=models.CharField(max_length=50)
    price=models.IntegerField()
    image=models.ImageField(upload_to='products/')
    generation=models.CharField(max_length=50 , blank=True)
    processor=models.CharField(max_length=100 , blank=True)
    ram=models.CharField(max_length=50 , blank=True)
    storage=models.CharField(max_length=100 , blank=True)
       
        
    
    


    def __str__(self):
        return self.name
