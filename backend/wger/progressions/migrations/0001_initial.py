import datetime

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]

    operations = [
        migrations.CreateModel(
            name='Skill',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('slug', models.SlugField(unique=True)),
                ('name', models.CharField(max_length=100)),
                ('description', models.TextField(blank=True)),
                ('order', models.PositiveSmallIntegerField(default=0)),
            ],
            options={'ordering': ['order', 'name']},
        ),
        migrations.CreateModel(
            name='SkillStep',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('order', models.PositiveSmallIntegerField()),
                ('name', models.CharField(max_length=120)),
                ('description', models.TextField(blank=True)),
                ('metric', models.CharField(choices=[('reps', 'Répétitions'), ('seconds', 'Secondes')], default='reps', max_length=10)),
                ('target_sets', models.PositiveSmallIntegerField(default=3)),
                ('target_value', models.PositiveSmallIntegerField()),
                ('equipment', models.CharField(blank=True, max_length=120)),
                ('skill', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='steps', to='progressions.skill')),
            ],
            options={'ordering': ['skill', 'order'], 'unique_together': {('skill', 'order')}},
        ),
        migrations.CreateModel(
            name='UserSkill',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('is_goal', models.BooleanField(default=True)),
                ('started_at', models.DateTimeField(auto_now_add=True)),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('current_step', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='+', to='progressions.skillstep')),
                ('skill', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='progressions.skill')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
            options={'unique_together': {('user', 'skill')}},
        ),
        migrations.CreateModel(
            name='StepLog',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('date', models.DateField(default=datetime.date.today)),
                ('sets', models.PositiveSmallIntegerField()),
                ('value', models.PositiveSmallIntegerField()),
                ('notes', models.CharField(blank=True, max_length=250)),
                ('validated', models.BooleanField(default=False)),
                ('step', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='logs', to='progressions.skillstep')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
            options={'ordering': ['-date', '-id']},
        ),
    ]
