from django.db import migrations

def create_vasya_user(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    vasya = User.objects.filter(username='vasya').first()
    if not vasya:
        vasya = User.objects.create_user(username='vasya', first_name='Вася', password=None)
        vasya.save()

def assign_vasya_to_posts(apps, schema_editor):
    NewsPost = apps.get_model('news', 'News_post')
    User = apps.get_model('auth', 'User')
    vasya = User.objects.filter(username='vasya').first()
    if vasya:
        for post in NewsPost.objects.filter(author__isnull=True):
            post.author = vasya
            post.save()

class Migration(migrations.Migration):
    dependencies = [
        ('news', '0001_initial'),  # зависимость от вашей начальной миграции
        ('auth', '__first__'),     # зависимость от auth, чтобы модель User была доступна
    ]
    operations = [
        migrations.RunPython(create_vasya_user),
        migrations.RunPython(assign_vasya_to_posts),
    ]