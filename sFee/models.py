from django.db import models


class Student(models.Model):

    usn = models.CharField(max_length=20)

    name = models.CharField(max_length=50)

    semester = models.IntegerField()

    exam_fee = models.FloatField()

    exam_fee_paid = models.BooleanField(default=False)

    def __str__(self):

        return self.usn