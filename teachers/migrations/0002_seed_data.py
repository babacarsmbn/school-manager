from django.db import migrations


def seed_teachers(apps, schema_editor):
    Teacher = apps.get_model("teachers", "Teacher")
    Teacher.objects.bulk_create(
        [
            Teacher(first_name="Mamadou", last_name="Ba", subject="Mathématiques"),
            Teacher(first_name="Aïssatou", last_name="Sy", subject="Informatique"),
            Teacher(first_name="Cheikh", last_name="Diallo", subject="Anglais"),
        ],
        ignore_conflicts=True,
    )


class Migration(migrations.Migration):

    dependencies = [
        ("teachers", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_teachers, migrations.RunPython.noop),
    ]
