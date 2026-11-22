from django.db import migrations


def seed_39_teachers(apps, schema_editor):
    Teacher = apps.get_model("teachers", "Teacher")
    first_names = [
        "Aïssatou", "Mamadou", "Fatou", "Ibrahima", "Mariama", "Cheikh",
        "Ndeye", "Ousmane", "Khady", "Abdou", "Adama", "Papa",
        "Coumba", "Modou", "Astou", "Babacar", "Rokhaya", "Serigne",
        "Bineta", "Pape", "Mame", "Seynabou", "Lamine", "Sokhna",
        "Alioune", "Aminata", "Djiby", "Salimata", "Abdoulaye", "Ndèye",
        "Baye", "Arame", "Moustapha", "Dieynaba", "Tidiane", "Hawa",
        "Boubacar", "Khadim", "Nafissatou",
    ]
    last_names = [
        "Diop", "Fall", "Ndiaye", "Sow", "Ba", "Sy",
        "Gueye", "Seck", "Sarr", "Thiam", "Mbaye", "Cisse",
        "Dieng", "Faye", "Ka", "Ndao", "Mane", "Camara",
        "Diallo", "Traore", "Niang", "Toure", "Gassama", "Deme",
        "Bodian", "Wade", "Diagne", "Konate", "Sene", "Lo",
        "Samb", "Ndoye", "Mbodj", "Diouf", "Beye", "Sagna",
        "Barry", "Mbacke", "Dia",
    ]
    subjects = [
        "Mathématiques", "Français", "Anglais", "Physique-Chimie",
        "Histoire-Géographie", "Informatique", "SVT", "Philosophie",
        "EPS", "Arts plastiques",
    ]
    teachers = [
        Teacher(
            first_name=first_names[number - 1],
            last_name=last_names[number - 1],
            subject=subjects[(number - 1) % len(subjects)],
            email=f"professeur{number:03d}@ecole.sn",
        )
        for number in range(1, 40)
    ]
    Teacher.objects.bulk_create(teachers)


def remove_39_teachers(apps, schema_editor):
    Teacher = apps.get_model("teachers", "Teacher")
    emails = [f"professeur{number:03d}@ecole.sn" for number in range(1, 40)]
    Teacher.objects.filter(email__in=emails).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("teachers", "0002_seed_data"),
    ]

    operations = [
        migrations.RunPython(seed_39_teachers, remove_39_teachers),
    ]
