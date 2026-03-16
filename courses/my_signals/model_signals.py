from django.db.models.signals import pre_save
from django.dispatch import receiver
from courses.models import Course


@receiver(pre_save, sender=Course)
def normalize_course_title(sender, instance, **kwargs):
    if instance.pk is None and instance.title:
        print(f"[MODEL SIGNAL] Normalizing title: {instance.title}")
        instance.title = instance.title.replace(' ', '_')
