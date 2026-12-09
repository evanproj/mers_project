# GitHub and Render deployment

The GitHub repository for this project is
<https://github.com/evanproj/mers_project>. The root-level `render.yaml`
describes one Render web service. It connects to an existing Render PostgreSQL
database using environment variables configured in the Render dashboard.

## Deploy with Render

1. Push the project to the repository's `main` branch.
2. In Render, choose **New > Blueprint**, connect the GitHub repository, and
   apply the Blueprint.
3. Configure `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` for
   the web service using the existing database's connection details. Keep
   credentials out of GitHub. The web service should be in the same region as
   the database so it can use the internal hostname.
4. Wait for the web service to finish deploying. The first free web-service
   request may take about a minute after inactivity.

The build command installs requirements, collects static files, and runs
migrations. The service uses Render's generated `SECRET_KEY` and disables
debug mode.

Free web services may spin down when idle.

## Local PostgreSQL

Set `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` in your
environment to connect both student and teacher records to the same PostgreSQL
database. The default local database name is `student_information_db`.

Run migrations from the student project:

```powershell
python student_information_system\manage.py migrate
```

The teacher database router sends teacher reads, writes, and migrations to the
same `default` database as student records.
