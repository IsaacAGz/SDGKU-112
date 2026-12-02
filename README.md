# Steps to create a Django Project

1. Create a folder for the new project
2. Open VS Code and a terminal at that project (or anyo other IDE)
3. Create a Virual Environment
- On Windows python -m venv venv. 
- On Mac python3 -m venv venv. 
4. Activate the Virual Environment
- On Windows: activate using .\venv\Scripts\activate
- On Mac: activate using source venv/Scripts/activate
5. Install Django using "pip install django"
6. Generate a requirements.txt file
- pip > freeze requirements.txt
7. Create the Django project
- django-admin startproject NAME_FOLDER .
8. Update settings.py to recognize **static** and **templates** folders
    8.1. Inside of static you can create three subfolders called: js, css, and images
9. Adding misc files: .gitignore, README.md

## Django Subcommands

1. To create a Django app
- python manage.py startapp APP_NAME
2. Run the Django server app
- python manage.py runserver
3. Verify no issues:
- python mange.py check
4. when creating a model:
- python manage.py makemigrations
5. to apply migrations to database
- python manage.py migrate