from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

from .models import Review


def update_vote_count(project):
    reviews = project.review_set.all()
    up_votes = reviews.filter(value='up').count()
    total_votes = reviews.count()

    project.vote_total = total_votes
    project.vote_ratio = int((up_votes / total_votes) * 100) if total_votes > 0 else 0
    project.save()


@receiver(post_save, sender=Review)
def review_saved(sender, instance, **kwargs):
    update_vote_count(instance.project)


@receiver(post_delete, sender=Review)
def review_deleted(sender, instance, **kwargs):
    update_vote_count(instance.project)
