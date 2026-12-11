from django.db import migrations

R, S = 'reps', 'seconds'

# (nom, description, métrique, séries, valeur cible, matériel)
SKILLS = [
    ('traction', 'Traction', "De la suspension simple à la traction explosive.", [
        ('Suspension à la barre', "Épaules actives, corps gainé, sans balancer.", S, 3, 20, 'Barre de traction'),
        ('Tractions négatives', "Monte avec la chaise, descends en 4 à 5 secondes.", R, 3, 5, 'Barre + chaise'),
        ('Tractions assistées (pieds sur chaise)', "Pieds sur la chaise pour aider le moins possible.", R, 3, 8, 'Barre + chaise'),
        ('Traction stricte', "Menton au-dessus de la barre, descente complète.", R, 3, 5, 'Barre de traction'),
        ('Traction stricte x10', "Même qualité, plus de volume.", R, 3, 10, 'Barre de traction'),
        ('Traction archer', "Un bras tire, l'autre reste plus tendu.", R, 3, 5, 'Barre de traction'),
        ('Traction explosive poitrine-barre', "Tire fort pour amener la poitrine à la barre.", R, 3, 5, 'Barre de traction'),
    ]),
    ('muscle-up', 'Muscle-up', "Passer au-dessus de la barre. Prérequis : tractions solides.", [
        ('Traction explosive', "Tire vite et haut, comme base de la transition.", R, 3, 5, 'Barre de traction'),
        ('Traction poitrine-barre', "Poitrine à la barre, coudes vers l'arrière.", R, 3, 5, 'Barre de traction'),
        ('Appui tendu sur barre', "Tiens-toi bras tendus au-dessus de la barre.", S, 3, 15, 'Barre de traction'),
        ('Transition négative', "Descends lentement de l'appui à la suspension.", R, 3, 3, 'Barre de traction'),
        ('Muscle-up assisté', "Pieds sur la chaise pour passer la transition.", R, 3, 3, 'Barre + chaise'),
        ('Muscle-up strict', "Sans élan, sans aide.", R, 3, 1, 'Barre de traction'),
    ]),
    ('pistol-squat', 'Pistol squat', "Squat complet sur une jambe.", [
        ('Squat poids du corps', "Squat profond, talons au sol.", R, 3, 20, 'Poids du corps'),
        ('Assis-debout sur chaise, une jambe', "Assieds-toi sur la chaise sur une jambe, relève-toi.", R, 3, 5, 'Chaise'),
        ('Squat bulgare', "Pied arrière posé sur la chaise.", R, 3, 10, 'Chaise'),
        ('Pistol assisté', "Une main sur un appui stable.", R, 3, 5, 'Poids du corps'),
        ('Pistol profondeur partielle', "Descends jusqu'à la chaise, sans t'asseoir.", R, 3, 5, 'Chaise'),
        ('Pistol squat complet', "Descente complète, jambe libre tendue.", R, 3, 5, 'Poids du corps'),
    ]),
    ('l-sit', 'L-sit', "Maintien jambes tendues, corps soutenu par les bras.", [
        ('Appui bras tendus sur chaises', "Pousse dans les chaises, épaules basses.", S, 3, 20, 'Chaise'),
        ('Genoux groupés (tuck)', "Genoux vers la poitrine, fesses décollées.", S, 3, 15, 'Chaise'),
        ('Tuck L-sit 20 s', "Même position, tenue plus longue.", S, 3, 20, 'Chaise'),
        ('Une jambe tendue', "Une jambe tendue, l'autre repliée.", S, 3, 15, 'Chaise'),
        ('L-sit complet', "Deux jambes tendues, parallèles au sol.", S, 3, 15, 'Chaise'),
        ('L-sit 30 s', "Maintien long et propre.", S, 3, 30, 'Chaise'),
    ]),
    ('front-lever', 'Front lever', "Corps horizontal en suspension, face au sol.", [
        ('Suspension active', "Omoplates serrées, corps gainé.", S, 3, 20, 'Barre de traction'),
        ('Relevés de genoux suspendu', "Monte les genoux à la poitrine, sans élan.", R, 3, 10, 'Barre de traction'),
        ('Tuck front lever', "Genoux groupés, dos horizontal.", S, 3, 10, 'Barre de traction'),
        ('Advanced tuck', "Dos plat, hanches ouvertes.", S, 3, 10, 'Barre de traction'),
        ('Une jambe tendue', "Une jambe tendue, l'autre repliée.", S, 3, 8, 'Barre de traction'),
        ('Straddle', "Jambes écartées tendues.", S, 3, 8, 'Barre de traction'),
        ('Front lever complet', "Corps entièrement tendu à l'horizontale.", S, 3, 5, 'Barre de traction'),
    ]),
    ('handstand', 'Poirier', "Équilibre sur les mains.", [
        ('Gainage planche', "Corps aligné, bassin neutre.", S, 3, 30, 'Poids du corps'),
        ('Pompes pike pieds surélevés', "Pieds sur la chaise, tête vers le sol.", R, 3, 8, 'Chaise'),
        ('Poirier dos au mur, 20 s', "Coup de pied, corps aligné contre le mur.", S, 3, 20, 'Mur'),
        ('Poirier face au mur, 30 s', "Ventre au mur, épaules ouvertes.", S, 3, 30, 'Mur'),
        ('Poirier libre 5 s', "Décolle du mur, cherche l'équilibre.", S, 3, 5, 'Poids du corps'),
        ('Poirier libre 15 s', "Équilibre tenu sans aide.", S, 3, 15, 'Poids du corps'),
    ]),
]


def seed(apps, schema_editor):
    Skill = apps.get_model('progressions', 'Skill')
    SkillStep = apps.get_model('progressions', 'SkillStep')
    for i, (slug, name, desc, steps) in enumerate(SKILLS):
        skill, _ = Skill.objects.get_or_create(
            slug=slug, defaults={'name': name, 'description': desc, 'order': i}
        )
        for n, (sname, sdesc, metric, sets, value, equip) in enumerate(steps, start=1):
            SkillStep.objects.get_or_create(
                skill=skill, order=n,
                defaults={'name': sname, 'description': sdesc, 'metric': metric,
                          'target_sets': sets, 'target_value': value, 'equipment': equip},
            )


class Migration(migrations.Migration):
    dependencies = [('progressions', '0001_initial')]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
