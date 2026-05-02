from django.db import models

class Order(models.Model):
    full_name = models.CharField(max_length=150)
    phone_number = models.CharField(max_length=20, help_text="e.g., 08012345678")
    delivery_address = models.TextField()
    state = models.CharField(max_length=100) 
    quantity = models.IntegerField(default=1)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')

    def __str__(self):
        return f"{self.full_name} - {self.quantity} Fan(s) to {self.state}"