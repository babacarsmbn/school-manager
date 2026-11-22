from django.db import migrations


def seed_500_students(apps, schema_editor):
    Student = apps.get_model("students", "Student")
    first_names = [
        "Awa", "Moussa", "Fatou", "Ibrahima", "Mariama", "Cheikh",
        "Ndeye", "Ousmane", "Khady", "Abdou", "Adama", "Papa",
        "Coumba", "Modou", "Astou", "Babacar", "Rokhaya", "Serigne",
        "Bineta", "Pape", "Mame", "Seynabou", "Lamine", "Sokhna",
        "Alioune",
    ]
    last_names = [
        "Diop", "Fall", "Ndiaye", "Sow", "Ba", "Sy",
        "Gueye", "Seck", "Sarr", "Thiam", "Mbaye", "Cisse",
        "Dieng", "Faye", "Ka", "Ndao", "Mane", "Camara",
        "Diallo", "Traore",
    ]
    students = [
        Student(
            first_name=first_names[(number - 1) // len(last_names)],
            last_name=last_names[(number - 1) % len(last_names)],
            email=f"etudiant{number:03d}@ecole.sn",
            phone="",
            classe=f"L{(number - 1) // 100 + 1}",
            active=True,
        )
        for number in range(1, 501)
    ]
    Student.objects.bulk_create(students, ignore_conflicts=True)


def remove_500_students(apps, schema_editor):
    Student = apps.get_model("students", "Student")
    emails = [f"etudiant{number:03d}@ecole.sn" for number in range(1, 501)]
    Student.objects.filter(email__in=emails).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("students", "0002_seed_data"),
    ]

    operations = [
        migrations.RunPython(seed_500_students, remove_500_students),
    ]
