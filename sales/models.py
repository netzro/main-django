# sales/models.py

from django.db import models

class Company(models.Model):
    company_id = models.AutoField(primary_key=True)
    company_name = models.CharField(max_length=255)
    headquaters_phone_number = models.IntegerField()

    class Meta:
        db_table = 'companies'
        verbose_name_plural = 'Companies'

    def __str__(self):
        return self.company_name

class Customer(models.Model):
    customer_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email_address = models.CharField(max_length=255, blank=True, null=True)
    no_of_complaints = models.IntegerField()

    class Meta:
        db_table = 'customers'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

class Item(models.Model):
    item_code = models.AutoField(primary_key=True)
    item = models.CharField(max_length=255)
    unit_price = models.FloatField()
    company = models.ForeignKey(Company, on_delete=models.CASCADE, blank=True, null=True)

    class Meta:
        db_table = 'items'

    def __str__(self):
        return self.item

class Sale(models.Model):
    purchase_id = models.AutoField(primary_key=True)
    date_of_payment = models.DateField()
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    item_code = models.ForeignKey(Item, on_delete=models.CASCADE, db_column='item_code')

    class Meta:
        db_table = 'sales'

    def __str__(self):
        return f"Sale #{self.purchase_id} - {self.customer.full_name} - {self.item_code.item}"

    @property
    def total_amount(self):
        return self.item_code.unit_price