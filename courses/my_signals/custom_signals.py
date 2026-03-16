from django.dispatch import Signal, receiver
from courses.models import Course

course_published = Signal()


@receiver(course_published, sender=Course)
def notify_course_published(sender, **kwargs):
    course = kwargs.get('course')
    print(f"[SIGNAL] Published course: {course.title}")
