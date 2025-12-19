from django.db import models

class CalcHistory(models.Model):
    a = models.FloatField()  # первое число
    b = models.FloatField()  # второе число
    operation = models.CharField(max_length=1)  # +, -, *, /
    result = models.FloatField()  # результат
    date = models.DateTimeField(auto_now_add=True)  # дата создания
    
    def __str__(self):
        return f'{self.a} {self.operation} {self.b} = {self.result}'