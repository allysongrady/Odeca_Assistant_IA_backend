# Generated migration for all meteo modules
# Author: Kiro AI Assistant
# Date: 2026-02-15

from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('localisation_app', '__first__'),
        ('gestionUtilisateur', '__first__'),
    ]

    operations = [
        # Table: meteo_statut
        migrations.CreateModel(
            name='MeteoStatut',
            fields=[
                ('id', models.SmallAutoField(primary_key=True, serialize=False)),
                ('label', models.CharField(max_length=100)),
            ],
            options={
                'db_table': 'meteo_statut',
                'verbose_name': 'Statut Météo',
                'verbose_name_plural': 'Statuts Météo',
            },
        ),

        # Table: meteo_station
        migrations.CreateModel(
            name='MeteoStation',
            fields=[
                ('id', models.AutoField(primary_key=True, serialize=False)),
                ('name', models.CharField(max_length=255)),
                ('location', models.CharField(blank=True, max_length=255, null=True)),
                ('latitude', models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True)),
                ('longitude', models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True)),
                ('altitude', models.DecimalField(blank=True, decimal_places=2, max_digits=7, null=True)),
                ('is_active', models.BooleanField(default=True)),
                ('installation_date', models.DateField(blank=True, null=True)),
                ('description', models.TextField(blank=True, null=True)),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('updated_at', models.DateTimeField(default=django.utils.timezone.now)),
            ],
            options={
                'db_table': 'meteo_station',
                'verbose_name': 'Station Météo',
                'verbose_name_plural': 'Stations Météo',
            },
        ),

        # Table: meteo_geodata
        migrations.CreateModel(
            name='MeteoGeoData',
            fields=[
                ('id_geodata', models.AutoField(primary_key=True, serialize=False)),
                ('description', models.CharField(max_length=200)),
                ('ref', models.CharField(max_length=200)),
            ],
            options={
                'db_table': 'meteo_geodata',
                'managed': False,
            },
        ),

        # Table: meteo_hangar
        migrations.CreateModel(
            name='MeteoHangar',
            fields=[
                ('hangar_id', models.AutoField(db_column='hangar_id', primary_key=True, serialize=False)),
                ('nom_hangar', models.CharField(blank=True, db_column='nom_hangar', max_length=64, null=True)),
                ('longitude', models.CharField(blank=True, db_column='longitude', max_length=17, null=True)),
                ('latitude', models.CharField(blank=True, db_column='latitude', max_length=18, null=True)),
                ('colline_id', models.IntegerField(blank=True, db_column='colline_id', null=True)),
                ('province_id', models.IntegerField(blank=True, db_column='province_id', null=True)),
                ('commune_id', models.IntegerField(blank=True, db_column='commune_id', null=True)),
                ('zone_id', models.IntegerField(blank=True, db_column='zone_id', null=True)),
            ],
            options={
                'db_table': 'meteo_hangar',
            },
        ),

        # Table: meteo_hopital_cds
        migrations.CreateModel(
            name='MeteoHopitalCds',
            fields=[
                ('id', models.AutoField(primary_key=True, serialize=False)),
                ('nom_fosa', models.CharField(blank=True, max_length=57, null=True)),
                ('province_id', models.IntegerField(blank=True, null=True)),
                ('commune_id', models.IntegerField(blank=True, null=True)),
                ('zone_id', models.IntegerField(blank=True, null=True)),
                ('colline_id', models.IntegerField(blank=True, null=True)),
                ('lat', models.CharField(blank=True, max_length=19, null=True)),
                ('lon', models.CharField(blank=True, max_length=18, null=True)),
            ],
            options={
                'db_table': 'meteo_hopital_cds',
                'managed': False,
            },
        ),

        # Table: meteo_marches
        migrations.CreateModel(
            name='MeteoMarches',
            fields=[
                ('marche_id', models.AutoField(primary_key=True, serialize=False)),
                ('description', models.CharField(max_length=100)),
                ('status', models.BooleanField(default=True)),
                ('date_fin_prix', models.DateField(blank=True, null=True)),
                ('latitude', models.CharField(default='-1', max_length=100)),
                ('longitude', models.CharField(default='-1', max_length=100)),
                ('telephone', models.IntegerField(blank=True, null=True)),
                ('province_id', models.IntegerField(blank=True, null=True)),
                ('commune_id', models.IntegerField(blank=True, null=True)),
                ('zone_id', models.IntegerField(blank=True, null=True)),
                ('colline_id', models.IntegerField(default=0)),
            ],
            options={
                'db_table': 'meteo_marches',
                'managed': False,
            },
        ),

        # Table: meteo_ponts
        migrations.CreateModel(
            name='MeteoPonts',
            fields=[
                ('id_pont', models.AutoField(primary_key=True, serialize=False)),
                ('code_pont', models.CharField(blank=True, max_length=50, null=True)),
                ('nom_pont', models.CharField(max_length=100)),
                ('type_pont', models.CharField(blank=True, max_length=50, null=True)),
                ('riviere', models.CharField(blank=True, max_length=100, null=True)),
                ('longueur_m', models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True)),
                ('largeur_m', models.DecimalField(blank=True, decimal_places=2, max_digits=8, null=True)),
                ('hauteur_m', models.DecimalField(blank=True, decimal_places=2, max_digits=8, null=True)),
                ('capacite_charge_tonnes', models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True)),
                ('etat_pont', models.CharField(blank=True, max_length=50, null=True)),
                ('date_construction', models.DateField(blank=True, null=True)),
                ('derniere_inspection', models.DateField(blank=True, null=True)),
                ('province_id', models.IntegerField(blank=True, null=True)),
                ('commune_id', models.IntegerField(blank=True, null=True)),
                ('zone_id', models.IntegerField(blank=True, null=True)),
                ('colline_id', models.IntegerField(blank=True, null=True)),
                ('latitude', models.CharField(blank=True, max_length=19, null=True)),
                ('longitude', models.CharField(blank=True, max_length=18, null=True)),
                ('status', models.BooleanField(default=True)),
                ('observations', models.TextField(blank=True, null=True)),
            ],
            options={
                'db_table': 'meteo_ponts',
                'managed': False,
            },
        ),

        # Table: meteo_routes
        migrations.CreateModel(
            name='MeteoRoutes',
            fields=[
                ('id_route', models.AutoField(primary_key=True, serialize=False)),
                ('code_route', models.CharField(blank=True, max_length=50, null=True)),
                ('nom_route', models.CharField(max_length=100)),
                ('type_route', models.CharField(blank=True, max_length=50, null=True)),
                ('longueur_km', models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True)),
                ('etat_route', models.CharField(blank=True, max_length=50, null=True)),
                ('date_construction', models.DateField(blank=True, null=True)),
                ('derniere_rehabilitation', models.DateField(blank=True, null=True)),
                ('province_id', models.IntegerField(blank=True, null=True)),
                ('commune_id', models.IntegerField(blank=True, null=True)),
                ('zone_id', models.IntegerField(blank=True, null=True)),
                ('colline_id', models.IntegerField(blank=True, null=True)),
                ('latitude_debut', models.CharField(blank=True, max_length=19, null=True)),
                ('longitude_debut', models.CharField(blank=True, max_length=18, null=True)),
                ('latitude_fin', models.CharField(blank=True, max_length=19, null=True)),
                ('longitude_fin', models.CharField(blank=True, max_length=18, null=True)),
                ('status', models.BooleanField(default=True)),
                ('observations', models.TextField(blank=True, null=True)),
            ],
            options={
                'db_table': 'meteo_routes',
                'managed': False,
            },
        ),

        # Table: meteo_universite
        migrations.CreateModel(
            name='MeteoUniversite',
            fields=[
                ('id_universite', models.AutoField(primary_key=True, serialize=False)),
                ('code_universite', models.CharField(blank=True, max_length=50, null=True)),
                ('nom_universite', models.CharField(max_length=150)),
                ('sigle', models.CharField(blank=True, max_length=20, null=True)),
                ('type_etablissement', models.CharField(blank=True, max_length=50, null=True)),
                ('secteur', models.CharField(blank=True, max_length=50, null=True)),
                ('date_creation', models.DateField(blank=True, null=True)),
                ('nombre_etudiants', models.IntegerField(blank=True, null=True)),
                ('nombre_facultes', models.IntegerField(blank=True, null=True)),
                ('adresse', models.CharField(blank=True, max_length=200, null=True)),
                ('telephone', models.CharField(blank=True, max_length=20, null=True)),
                ('email', models.CharField(blank=True, max_length=100, null=True)),
                ('site_web', models.CharField(blank=True, max_length=100, null=True)),
                ('province_id', models.IntegerField(blank=True, null=True)),
                ('commune_id', models.IntegerField(blank=True, null=True)),
                ('zone_id', models.IntegerField(blank=True, null=True)),
                ('colline_id', models.IntegerField(blank=True, null=True)),
                ('latitude', models.CharField(blank=True, max_length=19, null=True)),
                ('longitude', models.CharField(blank=True, max_length=18, null=True)),
                ('status', models.BooleanField(default=True)),
                ('observations', models.TextField(blank=True, null=True)),
            ],
            options={
                'db_table': 'meteo_universite',
                'managed': False,
            },
        ),

        # Table: meteo_weather_stationmeteo
        migrations.CreateModel(
            name='MeteoWeatherStationMeteo',
            fields=[
                ('id', models.BigAutoField(db_column='id', primary_key=True, serialize=False)),
                ('station_id', models.CharField(db_column='station_id', max_length=50)),
                ('description', models.CharField(blank=True, db_column='description', max_length=20, null=True)),
                ('nom', models.CharField(db_column='nom', max_length=50)),
                ('persone_nom', models.CharField(blank=True, db_column='persone_nom', max_length=20, null=True)),
                ('personne_prenom', models.CharField(blank=True, db_column='personne_prenom', max_length=20, null=True)),
                ('personne_email', models.CharField(blank=True, db_column='personne_email', max_length=50, null=True)),
                ('personne_tel', models.CharField(blank=True, db_column='personne_tel', max_length=20, null=True)),
                ('latitude', models.FloatField(db_column='latitude')),
                ('longitude', models.FloatField(db_column='longitude')),
                ('timezone', models.CharField(db_column='timezone', max_length=50)),
                ('etat_station', models.SmallIntegerField(db_column='etat_station')),
                ('altitude', models.FloatField(blank=True, db_column='altitude', null=True)),
                ('temperature', models.FloatField(blank=True, db_column='temperature', null=True)),
                ('humidite', models.FloatField(blank=True, db_column='humidite', null=True)),
                ('precipitation_24h', models.FloatField(blank=True, db_column='precipitation_24h', null=True)),
                ('vitesse_vent', models.FloatField(blank=True, db_column='vitesse_vent', null=True)),
                ('direction_vent', models.CharField(blank=True, db_column='direction_vent', max_length=10, null=True)),
                ('pression', models.FloatField(blank=True, db_column='pression', null=True)),
                ('statut', models.CharField(blank=True, db_column='statut', max_length=50, null=True)),
                ('derniere_mesure', models.DateTimeField(blank=True, db_column='derniere_mesure', null=True)),
                ('province_id', models.ForeignKey(db_column='province_id', on_delete=django.db.models.deletion.CASCADE, related_name='meteo_weather_station_provinces', to='localisation_app.syst_provinces')),
                ('commune_id', models.ForeignKey(db_column='commune_id', on_delete=django.db.models.deletion.CASCADE, related_name='meteo_weather_station_communes', to='localisation_app.syst_communes')),
                ('zone_id', models.ForeignKey(db_column='zone_id', on_delete=django.db.models.deletion.CASCADE, related_name='meteo_weather_station_zones', to='localisation_app.syst_zones')),
                ('colline_id', models.ForeignKey(db_column='colline_id', on_delete=django.db.models.deletion.CASCADE, related_name='meteo_weather_station_collines', to='localisation_app.syst_collines')),
            ],
            options={
                'db_table': 'meteo_weather_stationmeteo',
                'verbose_name': 'Station Météo',
            },
        ),

        # Table: meteo_weather_observationmeteo
        migrations.CreateModel(
            name='MeteoWeatherStationObservation',
            fields=[
                ('id', models.BigAutoField(db_column='id', primary_key=True, serialize=False)),
                ('obs_time_utc', models.DateTimeField(db_column='obs_time_utc')),
                ('obs_time_local', models.DateTimeField(db_column='obs_time_local')),
                ('epoch', models.BigIntegerField(db_column='epoch')),
                ('solar_radiation_high', models.FloatField(blank=True, db_column='solar_radiation_high', null=True)),
                ('uv_high', models.IntegerField(blank=True, db_column='uv_high', null=True)),
                ('winddir_avg', models.IntegerField(blank=True, db_column='winddir_avg', null=True)),
                ('humidity_high', models.IntegerField(blank=True, db_column='humidity_high', null=True)),
                ('humidity_low', models.IntegerField(blank=True, db_column='humidity_low', null=True)),
                ('humidity_avg', models.IntegerField(blank=True, db_column='humidity_avg', null=True)),
                ('temp_high', models.FloatField(blank=True, db_column='temp_high', null=True)),
                ('temp_low', models.FloatField(blank=True, db_column='temp_low', null=True)),
                ('temp_avg', models.FloatField(blank=True, db_column='temp_avg', null=True)),
                ('windspeed_high', models.FloatField(blank=True, db_column='windspeed_high', null=True)),
                ('windspeed_low', models.FloatField(blank=True, db_column='windspeed_low', null=True)),
                ('windspeed_avg', models.FloatField(blank=True, db_column='windspeed_avg', null=True)),
                ('windgust_high', models.FloatField(blank=True, db_column='windgust_high', null=True)),
                ('windgust_low', models.FloatField(blank=True, db_column='windgust_low', null=True)),
                ('windgust_avg', models.FloatField(blank=True, db_column='windgust_avg', null=True)),
                ('dewpt_high', models.FloatField(blank=True, db_column='dewpt_high', null=True)),
                ('dewpt_low', models.FloatField(blank=True, db_column='dewpt_low', null=True)),
                ('dewpt_avg', models.FloatField(blank=True, db_column='dewpt_avg', null=True)),
                ('windchill_high', models.FloatField(blank=True, db_column='windchill_high', null=True)),
                ('windchill_low', models.FloatField(blank=True, db_column='windchill_low', null=True)),
                ('windchill_avg', models.FloatField(blank=True, db_column='windchill_avg', null=True)),
                ('heatindex_high', models.FloatField(blank=True, db_column='heatindex_high', null=True)),
                ('heatindex_low', models.FloatField(blank=True, db_column='heatindex_low', null=True)),
                ('heatindex_avg', models.FloatField(blank=True, db_column='heatindex_avg', null=True)),
                ('pressure_max', models.FloatField(blank=True, db_column='pressure_max', null=True)),
                ('pressure_min', models.FloatField(blank=True, db_column='pressure_min', null=True)),
                ('pressure_trend', models.FloatField(blank=True, db_column='pressure_trend', null=True)),
                ('precip_rate', models.FloatField(blank=True, db_column='precip_rate', null=True)),
                ('precip_total', models.FloatField(blank=True, db_column='precip_total', null=True)),
                ('qc_status', models.IntegerField(db_column='qc_status')),
                ('created_at', models.DateTimeField(blank=True, db_column='created_at', null=True)),
                ('updated_at', models.DateTimeField(blank=True, db_column='updated_at', null=True)),
                ('station_id', models.CharField(blank=True, db_column='station_id', max_length=50, null=True)),
                ('alert_processed', models.BooleanField(db_column='alert_processed', default=False)),
            ],
            options={
                'db_table': 'meteo_weather_observationmeteo',
                'verbose_name': 'Observation Météo',
            },
        ),

        # Table: meteo_ecoles
        migrations.CreateModel(
            name='MeteoEcoles',
            fields=[
                ('id_ecole', models.AutoField(db_column='id_ecole', primary_key=True, serialize=False)),
                ('code_ecole', models.IntegerField(blank=True, db_column='code_ecole', null=True)),
                ('secterens', models.CharField(blank=True, db_column='secterens', max_length=32, null=True)),
                ('nom_ecole', models.CharField(blank=True, db_column='nom_ecole', max_length=70, null=True)),
                ('latitude', models.CharField(blank=True, db_column='latitude', max_length=19, null=True)),
                ('longitude', models.CharField(blank=True, db_column='longitude', max_length=18, null=True)),
                ('province_id', models.ForeignKey(blank=True, db_column='province_id', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='syst_provinces', to='localisation_app.syst_provinces')),
                ('commune_id', models.ForeignKey(blank=True, db_column='commune_id', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='syst_communes', to='localisation_app.syst_communes')),
                ('zone_id', models.ForeignKey(blank=True, db_column='zone_id', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='syst_zones', to='localisation_app.syst_zones')),
                ('colline_id', models.ForeignKey(blank=True, db_column='colline_id', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='syst_collines', to='localisation_app.syst_collines')),
            ],
            options={
                'db_table': 'meteo_ecoles',
            },
        ),

        # Table: meteo_alert_interne
        migrations.CreateModel(
            name='MeteoAlertInterne',
            fields=[
                ('alert_interne_id', models.AutoField(db_column='alert_interne_id', primary_key=True, serialize=False)),
                ('severity', models.SmallIntegerField(db_column='severity')),
                ('indicateur', models.TextField(db_column='indicateur')),
                ('date_save', models.DateTimeField(auto_now_add=True, db_column='date_save')),
                ('statut_alert_interne', models.IntegerField(db_column='statut_alert_interne', default=1)),
                ('id_config', models.IntegerField(blank=True, db_column='id_config', null=True)),
                ('colline_id', models.ForeignKey(blank=True, db_column='colline_id', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='alerts_colline', to='localisation_app.syst_collines')),
                ('station_id', models.ForeignKey(blank=True, db_column='station_id', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='alerts_station', to='meteo_app.MeteoWeatherStationMeteo')),
                ('province_id', models.ForeignKey(blank=True, db_column='province_id', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='alerts_province', to='localisation_app.syst_provinces')),
                ('commune_id', models.ForeignKey(blank=True, db_column='commune_id', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='alerts_commune', to='localisation_app.syst_communes')),
                ('zone_id', models.ForeignKey(blank=True, db_column='zone_id', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='alerts_zone', to='localisation_app.syst_zones')),
            ],
            options={
                'db_table': 'meteo_alert_interne',
            },
        ),

        # Table: meteo_incident
        migrations.CreateModel(
            name='MeteoIncident',
            fields=[
                ('incident_id', models.AutoField(db_column='incident_id', primary_key=True, serialize=False)),
                ('type_incident_id', models.SmallIntegerField(db_column='type_incident_id')),
                ('commentaire', models.TextField(db_column='commentaire')),
                ('date_save', models.DateTimeField(auto_now_add=True, db_column='date_save')),
                ('commentaire_traitement', models.TextField(blank=True, db_column='commentaire_traitement', null=True)),
                ('statut_incident', models.SmallIntegerField(blank=True, db_column='statut_incident', default=1)),
                ('date_traitement', models.DateTimeField(blank=True, db_column='date_traitement', null=True)),
                ('code_intervention', models.CharField(blank=True, db_column='code_intervention', max_length=50, null=True)),
                ('user_id', models.ForeignKey(blank=True, db_column='user_id', null=True, on_delete=django.db.models.deletion.CASCADE, to='gestionUtilisateur.admin_user_new')),
                ('id_alert', models.ForeignKey(blank=True, db_column='id_alert', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='alerts', to='meteo_app.MeteoAlertInterne')),
            ],
            options={
                'db_table': 'meteo_incident',
                'verbose_name': 'Incident Météo',
            },
        ),

        # Table: meteo_quality_daily
        migrations.CreateModel(
            name='MeteoQualityDaily',
            fields=[
                ('id', models.BigAutoField(primary_key=True, serialize=False)),
                ('day_date', models.DateField()),
                ('expected_slots', models.IntegerField(default=288)),
                ('received_slots', models.IntegerField(default=0)),
                ('completeness_packets', models.FloatField(default=0.0)),
                ('completeness_fields', models.FloatField(blank=True, null=True)),
                ('on_time_slots', models.IntegerField(default=0)),
                ('delayed_slots', models.IntegerField(default=0)),
                ('critical_slots', models.IntegerField(default=0)),
                ('avg_delay_minutes', models.FloatField(blank=True, null=True)),
                ('valid_measures', models.IntegerField(default=0)),
                ('invalid_measures', models.IntegerField(default=0)),
                ('precision_level', models.CharField(blank=True, max_length=10, null=True)),
                ('quality_score', models.FloatField(default=0.0)),
                ('global_status', models.CharField(max_length=10)),
                ('notes', models.TextField(blank=True, null=True)),
                ('computed_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('station', models.ForeignKey(db_column='station_id', on_delete=django.db.models.deletion.CASCADE, related_name='quality_records', to='meteo_app.MeteoStation')),
                ('statut', models.ForeignKey(db_column='statut_id', on_delete=django.db.models.deletion.CASCADE, related_name='quality_records_statut', to='meteo_app.MeteoStatut')),
            ],
            options={
                'db_table': 'meteo_quality_daily',
                'verbose_name': 'Qualité Quotidienne Météo',
                'verbose_name_plural': 'Qualités Quotidiennes Météo',
            },
        ),

        # Indexes for meteo_station
        migrations.AddIndex(
            model_name='meteostation',
            index=models.Index(fields=['is_active'], name='meteo_stati_is_acti_idx'),
        ),
        migrations.AddIndex(
            model_name='meteostation',
            index=models.Index(fields=['location'], name='meteo_stati_locatio_idx'),
        ),

        # Indexes for meteo_quality_daily
        migrations.AddIndex(
            model_name='meteoqualitydaily',
            index=models.Index(fields=['station', 'day_date'], name='meteo_quali_station_day_idx'),
        ),
        migrations.AddIndex(
            model_name='meteoqualitydaily',
            index=models.Index(fields=['day_date'], name='meteo_quali_day_dat_idx'),
        ),

        # Unique constraint for meteo_quality_daily
        migrations.AddConstraint(
            model_name='meteoqualitydaily',
            constraint=models.UniqueConstraint(fields=['station', 'day_date'], name='uq_station_date'),
        ),
    ]
