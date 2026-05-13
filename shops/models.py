from django.db import models

class Shop(models.Model):
    name    = models.CharField(max_length=200)
    email   = models.TextField()   # stored as "a@b.com,c@d.com"
    phone   = models.TextField()   # stored as "1234,5678"
    address = models.CharField(max_length=500)

    def email_list(self):
        return self.email.split(",") if self.email else []

    def phone_list(self):
        return self.phone.split(",") if self.phone else []

    def __str__(self):
        return self.name