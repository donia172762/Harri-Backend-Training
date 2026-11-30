# Task 2 – Student Management REST API

## 1. Project Overview

The Student Management REST API is a backend application developed using Python, Django, Django REST Framework (DRF), and MySQL.

The project provides RESTful APIs for retrieving, creating, and deleting student records. It also calculates student ages dynamically based on their birth dates without storing age as a separate database column.

The project demonstrates database integration, Django ORM, database migrations, serialization, API development, and the differences between Model First and Table First approaches.

## 2. Project Objectives

- Build a backend application using Django.
- Connect Django to a MySQL database.
- Create database tables using Raw SQL and Django ORM.
- Understand Model First and Table First approaches.
- Create and test multiple database migrations.
- Develop RESTful APIs using Django REST Framework.
- Validate incoming request data.
- Calculate student ages dynamically.
- Handle HTTP requests, responses, and status codes.
- Manage project dependencies using UV.
- Use Git and GitHub for version control.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Django | Backend web framework |
| Django REST Framework | REST API development |
| MySQL | Relational database management |
| MySQL Workbench | Database management and SQL execution |
| Django ORM | Database interaction |
| mysqlclient | Django and MySQL database connection |
| UV | Python dependency and environment management |
| Git | Version control |
| GitHub | Source code hosting |
| Visual Studio Code | Development environment |

## 4. Project Structure

```text
Task2/
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── students/
│   ├── migrations/
│   │   ├── __init__.py
│   │   ├── 0001_initial.py
│   │   ├── 0002_students.py
│   │   └── 0003_student_phone.py
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── manage.py
├── pyproject.toml
├── uv.lock
├── .python-version
└── README.md
```

### Main File Responsibilities

| File | Responsibility |
|---|---|
| `models.py` | Defines database models and fields |
| `serializers.py` | Handles serialization, deserialization, validation, and age calculation |
| `views.py` | Handles HTTP requests and application logic |
| `urls.py` | Defines API endpoints and URL routing |
| `settings.py` | Contains application and database configuration |
| `migrations/` | Stores database migration history |
| `manage.py` | Executes Django management commands |
| `pyproject.toml` | Defines project dependencies |
| `uv.lock` | Stores resolved dependency versions |

## 5. Database Design

The project uses a MySQL database named `students_db`.

Two database tables were created to demonstrate different database development approaches.

| Model | Database Table | Approach |
|---|---|---|
| Student | students_student | Model First |
| Students | students | Table First |

### Students Table

| Column | Data Type | Description |
|---|---|---|
| id | INT | Primary key with auto-increment |
| name | VARCHAR(100) | Student name |
| email | VARCHAR(254) | Student email address |
| birth_date | DATE | Student date of birth |
| created | DATETIME | Record creation timestamp |
| updated | DATETIME | Record modification timestamp |

The Model First table also contains an optional `phone` field, which was added during the multiple migrations experiment.

The `age` field is not stored in the database. It is calculated dynamically using the student's birth date.

## 6. Raw SQL Implementation

The database and the Table First students table were created manually using MySQL Workbench.

### Create Database

```sql
CREATE DATABASE students_db;

USE students_db;
```

### Create Students Table

```sql
CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(254) NOT NULL,
    birth_date DATE NOT NULL,
    created DATETIME NOT NULL
        DEFAULT CURRENT_TIMESTAMP,
    updated DATETIME NOT NULL
        DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP
);
```

### Insert Sample Data

```sql
INSERT INTO students (name, email, birth_date)
VALUES
    ('Ahmed', 'ahmad@example.com', '2002-05-10'),
    ('Sara', 'sara@example.com', '2003-08-15'),
    ('Omar', 'omar@example.com', '2000-12-20');
```

### Retrieve Students

```sql
SELECT * FROM students;
```

### Update a Student

```sql
UPDATE students
SET name = 'Ahmed'
WHERE id = 1;
```

### Inspect Table Structure

```sql
DESCRIBE students;
```

## 7. Model First Approach

In the Model First approach, the Django model is defined before creating the database table.

Django migrations are responsible for creating and modifying the database structure.

Workflow:

```text
Django Model
    ↓
makemigrations
    ↓
migrate
    ↓
Database Table
```

Example model:

```python
class Student(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    birth_date = models.DateField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    phone = models.CharField(
        max_length=20,
        null=True,
        blank=True
    )
```

Django creates and manages the `students_student` table through migrations.

## 8. Table First Approach

In the Table First approach, the database table is created manually using SQL before defining the Django model.

Django provides the `inspectdb` command to generate model definitions from existing database tables.

```bash
uv run python manage.py inspectdb students
```

Workflow:

```text
Raw SQL
    ↓
Existing Database Table
    ↓
inspectdb
    ↓
Django Model
```

The generated model is configured using:

```python
class Meta:
    managed = False
    db_table = 'students'
```

- `managed = False` prevents Django migrations from managing the table structure.
- `db_table` specifies the existing database table name.

Although the model is unmanaged, Django ORM can still retrieve, insert, update, and delete records.

The REST APIs in this project use the Table First `Students` model.

## 9. Model First vs. Table First

| Feature | Model First | Table First |
|---|---|---|
| Starting point | Django model | Existing database table |
| Table creation | Django migrations | Raw SQL |
| Schema management | Django | Database developer |
| Model generation | Written manually | Generated using inspectdb |
| Managed property | True by default | False |
| ORM support | Yes | Yes |

## 10. Database Migrations

Multiple migrations were created and tested to understand how Django handles database schema changes.

| Migration | Description |
|---|---|
| 0001_initial | Creates the Model First student table |
| 0002_students | Registers the unmanaged Students model |
| 0003_student_phone | Adds the optional phone field to the managed Student model |

### Migration Commands

Create migration files:

```bash
uv run python manage.py makemigrations students
```

Apply migrations:

```bash
uv run python manage.py migrate
```

Display migration status:

```bash
uv run python manage.py showmigrations students
```

Display generated SQL:

```bash
uv run python manage.py sqlmigrate students 0001
```

### Multiple Migration Behavior

Django records applied migrations in the `django_migrations` table.

```sql
SELECT *
FROM django_migrations
WHERE app = 'students';
```

When the migrate command is executed again, Django applies only unapplied migrations instead of recreating existing tables.

The unmanaged model migration does not create another students table because `managed` is set to `False`.

## 11. Django ORM

Django ORM allows the application to interact with the database using Python instead of writing SQL for every operation.

### Retrieve All Students

```python
Students.objects.all()
```

Equivalent SQL:

```sql
SELECT * FROM students;
```

### Retrieve a Specific Student

```python
Students.objects.get(id=1)
```

Equivalent SQL:

```sql
SELECT * FROM students WHERE id = 1;
```

### Create a Student

The API creates student records using:

```python
serializer.save()
```

### Delete a Student

```python
student.delete()
```

The ORM translates these operations into database queries.

## 12. Serialization and Deserialization

Django REST Framework serializers convert model instances into serializable data that can be rendered as JSON.

They also validate and deserialize incoming request data.

### Serialization

```python
serializer = StudentSerializer(students, many=True)
```

Used when retrieving multiple student records.

### Deserialization

```python
serializer = StudentSerializer(data=request.data)
```

Used when receiving data from a POST request.

### Data Validation

```python
serializer.is_valid()
```

### Saving Validated Data

```python
serializer.save()
```

### Read-Only Fields

```python
read_only_fields = ['created', 'updated']
```

The creation and modification timestamps are not required from the API client.

## 13. Dynamic Age Calculation

Student age is calculated using Django REST Framework's `SerializerMethodField`.

```python
age = serializers.SerializerMethodField()
```

The age calculation method is:

```python
def get_age(self, obj):
    today = date.today()
    age = today.year - obj.birth_date.year

    if (today.month, today.day) < (
        obj.birth_date.month,
        obj.birth_date.day
    ):
        age = age - 1

    return age
```

The method calculates the difference between the current year and the birth year, then subtracts one year if the student's birthday has not occurred yet.

### Advantages

- No additional database column is required.
- Age is calculated dynamically.
- Age remains accurate as time passes.
- No database migration is required for the calculated field.
- Avoids storing redundant information.

## 14. Database-Generated Timestamps

The Table First database uses MySQL default timestamp values.

The Django model represents database-generated defaults using:

```python
from django.db.models.functions import Now

created = models.DateTimeField(db_default=Now())
updated = models.DateTimeField(db_default=Now())
```

After creating a student, the instance is refreshed from the database:

```python
student = serializer.save()
student.refresh_from_db()
```

This retrieves the actual database-generated values before serializing the response.

## 15. REST API Endpoints

Base URL:

```text
http://127.0.0.1:8000/api/students/
```

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/students/` | Retrieve all students |
| POST | `/api/students/` | Create a new student |
| DELETE | `/api/students/{id}/` | Delete a specific student |

### GET – Retrieve All Students

Request:

```http
GET /api/students/
```

Example response:

```json
[
    {
        "id": 1,
        "age": 24,
        "name": "Ahmed",
        "email": "ahmad@example.com",
        "birth_date": "2002-05-10",
        "created": "2026-11-28T20:24:28Z",
        "updated": "2026-11-28T20:28:31Z"
    }
]
```

Success status:

```text
200 OK
```

The returned age depends on the date when the request is executed.

### POST – Create a New Student

Request:

```http
POST /api/students/
Content-Type: application/json
```

Request body:

```json
{
    "name": "Lina",
    "email": "lina@example.com",
    "birth_date": "2005-07-12"
}
```

Example response:

```json
{
    "id": 5,
    "age": 21,
    "name": "Lina",
    "email": "lina@example.com",
    "birth_date": "2005-07-12",
    "created": "2026-11-30T12:17:10Z",
    "updated": "2026-11-30T12:17:10Z"
}
```

Success status:

```text
201 Created
```

Invalid input returns:

```text
400 Bad Request
```

### DELETE – Delete a Student

Request:

```http
DELETE /api/students/6/
```

The student is retrieved using:

```python
student = get_object_or_404(Students, id=id)
```

The selected student is deleted using:

```python
student.delete()
```

Success status:

```text
204 No Content
```

If the student does not exist:

```text
404 Not Found
```

The deletion endpoint accepts DELETE requests rather than GET requests to prevent accidental deletion when opening a URL in a browser.

## 16. CRUD Operations

CRUD stands for Create, Read, Update, and Delete.

| Operation | HTTP Method | Implementation |
|---|---|---|
| Create | POST | Implemented |
| Read | GET | Implemented |
| Update | PUT / PATCH | Not implemented |
| Delete | DELETE | Implemented |

The Update API is outside the current project requirements.

## 17. HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 OK | Request completed successfully |
| 201 Created | A new student was created |
| 204 No Content | Successful deletion with no response body |
| 400 Bad Request | Invalid request data |
| 404 Not Found | Requested student does not exist |
| 405 Method Not Allowed | Unsupported HTTP method |
| 500 Internal Server Error | Unexpected server-side error |

## 18. Application Workflow

```text
Client
    ↓
HTTP Request
    ↓
URL Routing
    ↓
Django View
    ↓
Serializer / Django ORM
    ↓
MySQL Database
    ↓
Serializer
    ↓
JSON Response
    ↓
Client
```

Each application component has a separate responsibility, making the project easier to maintain and extend.

## 19. Installation and Setup

### Prerequisites

- Python compatible with the project's `.python-version`
- UV
- MySQL Server
- MySQL Workbench (optional)
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/donia172762/Harri-Backend-Training.git
```

### Step 2: Navigate to the Project

```bash
cd Harri-Backend-Training/Task2
```

### Step 3: Install Dependencies

```bash
uv sync
```

### Step 4: Configure MySQL

Create the `students_db` database and the unmanaged `students` table using the SQL statements provided in Section 6.

The unmanaged table must be created manually because Django migrations do not create it.

### Step 5: Configure Database Credentials

The Django database configuration uses MySQL:

```python
import os

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'students_db',
        'USER': 'root',
        'PASSWORD': os.environ.get('MYSQL_PASSWORD'),
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

Set the MySQL password as an environment variable.

Windows PowerShell:

```powershell
$env:MYSQL_PASSWORD = "your_mysql_password"
```

Linux or macOS:

```bash
export MYSQL_PASSWORD="your_mysql_password"
```

Replace the placeholder with your actual MySQL password.

### Step 6: Apply Migrations

```bash
uv run python manage.py migrate
```

### Step 7: Run the Development Server

```bash
uv run python manage.py runserver
```

### Step 8: Access the API

Open:

```text
http://127.0.0.1:8000/api/students/
```

## 20. API Testing

The APIs can be tested using the Django REST Framework browsable API or an HTTP client such as Postman.

Testing scenarios include:

- Retrieving student records.
- Checking calculated student ages.
- Creating a student using a POST request.
- Checking inserted records in MySQL.
- Sending a DELETE request for a specific student.
- Sending a DELETE request for a nonexistent student.
- Checking unsupported HTTP methods.
- Verifying database changes using SQL queries.

Database verification:

```sql
SELECT id, name FROM students;
```

## 21. Challenges and Solutions

| Challenge | Solution |
|---|---|
| Connecting Django to MySQL | Configured the MySQL backend and installed mysqlclient |
| Using an existing database table | Used inspectdb and managed=False |
| Avoiding repeated table creation | Used Django migration tracking |
| Calculating age without storing it | Used SerializerMethodField |
| Handling missing POST responses | Returned a Response for valid and invalid requests |
| Serializing database-generated timestamps | Used refresh_from_db() |
| Handling nonexistent student IDs | Used get_object_or_404 |
| Preventing deletion through GET | Restricted the deletion endpoint to DELETE requests |

## 22. Security and Version Control

The MySQL password is provided through an environment variable rather than being hardcoded in the source code.

Sensitive and unnecessary local files are excluded from version control, including:

```text
.env
.venv/
__pycache__/
*.pyc
.vscode/
db.sqlite3
```

This project is intended for local development and backend training. Production deployment would require additional security configuration, authentication, permissions, and environment-specific settings.

## 23. Learning Outcomes

Through this project, the following backend development concepts were explored:

- Python and Django fundamentals.
- Django REST Framework.
- Relational database design.
- MySQL and Raw SQL.
- Model First and Table First development.
- Managed and unmanaged Django models.
- Database migrations and migration dependencies.
- Django ORM and QuerySets.
- Serialization and deserialization.
- Dynamic calculated fields.
- REST API design.
- CRUD operations.
- HTTP methods and status codes.
- Request validation and error handling.
- Database-generated default values.
- Environment variables.
- Dependency management using UV.
- Git and GitHub version control.
- API debugging and database verification.

## 24. Future Improvements

- Implement student update APIs using PUT and PATCH.
- Add authentication and authorization.
- Add advanced input validation.
- Add search, filtering, and pagination.
- Implement automated API tests.
- Add Swagger or OpenAPI documentation.
- Prepare the application for production deployment.

## 25. Conclusion

This project demonstrates the development of a student management backend application using Django, Django REST Framework, and MySQL.

It combines Raw SQL and Django ORM to explore different database management approaches while implementing REST APIs for retrieving, creating, and deleting student records.

The project also demonstrates dynamic age calculation, multiple migrations, database-generated timestamps, request validation, and HTTP response handling.

---

**Project:** Harri Backend Training

**Task:** Task 2

**Category:** Backend Development

**Purpose:** Learning and practical implementation of backend development concepts.
