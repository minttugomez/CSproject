# Cyber Security project

## Security warning!
This application is meant for cyber security testing and contains security flaws. 
For your own safety, do not use this application for any other purposes!

## Installation instructions
1. Install django
```bash
pip install django
```
2. Clone the repository
```bash
git clone https://github.com/minttugomez/CSproject
```
3. Navigate to the webapp folder
```bash
cd CSproject/webapp
```
4. Create a database
```bash
python manage.py migrate
```
5. Create admin user
```bash
python manage.py createsuperuser
```
6. Run the web application
```bash
python manage.py runserver
```
7. Open http://127.0.0.1:8000/polls/ and log in. Notes can be found at /polls/notes/ and new accounts can be created in /admin/ -> "Users" -> "Add user". Polls can be created through admin menu and found at /polls/