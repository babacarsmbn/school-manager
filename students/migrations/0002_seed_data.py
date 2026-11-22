from django.db import migrations


def seed_students(apps, schema_editor):
    Student = apps.get_model("students", "Student")
    Student.objects.bulk_create(
        [
            Student(
                first_name="Awa",
                last_name="Diop",
                email="awa.diop@ecole.sn",
                phone="77 123 45 67",
                classe="L1",
                active=True,
            ),
            Student(
                first_name="Moussa",
                last_name="Fall",
                email="moussa.fall@ecole.sn",
                phone="",
                classe="L2",
                active=True,
            ),
            Student(
                first_name="Fatou",
                last_name="Ndiaye",
                email="fatou.ndiaye@ecole.sn",
                phone="",
                classe="L1",
                active=False,
            ),
            Student(
                first_name="Ibrahima",
                last_name="Sow",
                email="ibrahima.sow@ecole.sn",
                phone="",
                classe="L3",
                active=True,
            ),
        ],
        ignore_conflicts=True,
    )


class Migration(migrations.Migration):

    dependencies = [
        ("students", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_students, migrations.RunPython.noop),
    ]
