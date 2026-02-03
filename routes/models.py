from django.db import models


class Airport(models.Model):
    
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    
    # Tree connections
    left_child = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='left_parent')
    right_child = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='right_parent')
    
    # Durations in km
    left_duration = models.IntegerField(null=True, blank=True)
    right_duration = models.IntegerField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.code} - {self.name}"
