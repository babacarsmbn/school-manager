from django.db import migrations


def update_student_names(apps, schema_editor):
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

    for number in range(1, 501):
        updated = Student.objects.filter(
            email=f"etudiant{number:03d}@ecole.sn"
        ).update(
            first_name=first_names[(number - 1) // len(last_names)],
            last_name=last_names[(number - 1) % len(last_names)],
        )
        if not updated:
            break


class Migration(migrations.Migration):

    dependencies = [
        ("students", "0003_seed_500_students"),
    ]

    operations = [
        migrations.RunPython(update_student_names, migrations.RunPython.noop),
    ]
