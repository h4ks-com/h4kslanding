from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("webapp", "0008_alter_app_color_alter_featuredproject_color_and_more"),
    ]

    operations = [
        migrations.DeleteModel(name="ChatLine"),
    ]
