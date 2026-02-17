import os
import PyPDF2
import json
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import RegistrationForm, LoginForm, ResumeUploadForm
from .models import Resume

def landing_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'landing.html')

def registration_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
        form = RegistrationForm()
    return render(request, 'registration.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})


@login_required
def home_view(request):
    resume_id = request.session.get('last_resume_id')
    resume_data = Resume.objects.filter(id=resume_id).first() if resume_id else None
    
    skill_map = {
        'python': {
            'beginner': {
                'desc': 'Master the foundations of Python programming.',
                'lessons': [
                    {'title': '1. Python Introduction', 'content': 'Python is a high-level, general-purpose language. It emphasizes readability with its notable use of significant indentation.'},
                    {'title': '2. Variables & Data Types', 'content': 'Python is dynamically typed. Key types include int, float, str, bool, list, and dict.'},
                    {'title': '3. Control Flow', 'content': 'Use if/elif/else for branching. Loops include for (iterating over sequences) and while (condition-based).'},
                    {'title': '4. Basic Functions', 'content': 'Functions are defined using the "def" keyword. They help organize and reuse code components.'}
                ],
                'assessment': [
                    {'q': 'What is the correct syntax to output "Hello" in Python?', 'o': ['echo "Hello"', 'p("Hello")', 'print("Hello")', 'console.log("Hello")'], 'a': 'print("Hello")'},
                    {'q': 'How do you create a list in Python?', 'o': ['list[]', '[]', '{}', '()'], 'a': '[]'},
                    {'q': 'Which of these is NOT a valid Python variable name?', 'o': ['my_var', '_var', '2var', 'Var'], 'a': '2var'},
                    {'q': 'What does "len([1, 2, 3])" return?', 'o': ['2', '3', '4', 'Error'], 'a': '3'}
                ]
            },
            'intermediate': {
                'desc': 'Deep dive into Pythonic patterns and OOP.',
                'lessons': [
                    {'title': '1. List Comprehensions', 'content': 'A concise way to create lists. Syntax: [expression for item in iterable if condition].'},
                    {'title': '2. OOP Principles', 'content': 'Classes define objects. Use "__init__" for constructors and "self" to reference the instance.'},
                    {'title': '3. Error Handling', 'content': 'Handle exceptions using try/except/finally blocks to prevent program crashes.'},
                    {'title': '4. Decorators', 'content': 'Decorators are functions that wrap other functions to modify their behavior without changing code.'}
                ],
                'assessment': [
                    {'q': 'Which keyword is used to define a class?', 'o': ['object', 'def', 'class', 'struct'], 'a': 'class'},
                    {'q': 'What is the purpose of "__init__"?', 'o': ['To finalize an object', 'To initialize object attributes', 'To delete an object', 'To import modules'], 'a': 'To initialize object attributes'},
                    {'q': 'How do you handle a specific exception?', 'o': ['catch Exception:', 'except Exception:', 'handle Error:', 'try Exception:'], 'a': 'except Exception:'}
                ]
            },
            'advanced': {
                'desc': 'Advanced performance, concurrency, and metaprogramming.',
                'lessons': [
                    {'title': '1. Generators & Iterators', 'content': 'Generators use the "yield" keyword to produce values lazily, saving memory.'},
                    {'title': '2. Context Managers', 'content': 'Managed using "with" statements (e.g., file handling) to ensure clean resource management.'},
                    {'title': '3. Metaprogramming', 'content': 'Writing code that manipulates code, often using metaclasses or introspective tools.'},
                    {'title': '4. AsyncIO & Concurrency', 'content': 'Use async/await for non-blocking I/O operations, making apps highly efficient.'}
                ],
                'assessment': [
                    {'q': 'What does "async" keyword do?', 'o': ['Runs code faster', 'Defines a coroutine', 'Stops the program', 'Clears memory'], 'a': 'Defines a coroutine'},
                    {'q': 'Which keyword is used in a Generator function?', 'o': ['yield', 'return', 'stop', 'produce'], 'a': 'yield'},
                    {'q': 'The "with" statement is used with which pattern?', 'o': ['Decorators', 'Context Managers', 'Generators', 'Closures'], 'a': 'Context Managers'}
                ],
                'link': '#'
            }
        },
        'django': {
            'beginner': {
                'desc': 'Build your first web application with Django.',
                'lessons': [
                    {'title': '1. MTV Architecture', 'content': 'Django uses Model-Template-View. Models handle data, Templates handle UI, and Views handle logic.'},
                    {'title': '2. URL Routing', 'content': 'Map URLs to view functions in urls.py using path() or re_path().'},
                    {'title': '3. Creating Templates', 'content': 'Use the Django Template Language (DTL) for dynamic HTML. Keywords: {{ var }}, {% logic %}.'},
                    {'title': '4. Simple Views', 'content': 'Function-Based Views (FBVs) take a web request and return a web response.'}
                ],
                'assessment': [
                    {'q': 'What does MTV stand for?', 'o': ['Model Template View', 'Model Type View', 'Main Template View', 'Model Template Variable'], 'a': 'Model Template View'},
                    {'q': 'Where do you define URL patterns?', 'o': ['views.py', 'settings.py', 'urls.py', 'models.py'], 'a': 'urls.py'}
                ],
                'link': '#'
            },
            'intermediate': {
                'desc': 'Advanced features for professional Django apps.',
                'lessons': [
                    {'title': '1. Django ORM', 'content': 'Interact with your database using Python objects instead of SQL. Models define your schema.'},
                    {'title': '2. Django Forms', 'content': 'Handle user input safely, including validation and CSRF protection.'},
                    {'title': '3. Class-Based Views', 'content': 'Reuse logic using classes. Built-in views like ListView and DetailView save time.'},
                    {'title': '4. User Auth', 'content': 'Django provides a robust authentication system for login, logout, and permissions.'}
                ],
                'assessment': [
                    {'q': 'What does ORM stand for?', 'o': ['Object Relational Mapping', 'Object Real Model', 'On Real Memory', 'Original Route Manager'], 'a': 'Object Relational Mapping'},
                    {'q': 'Which tool prevents Cross-Site Request Forgery?', 'o': ['SSL', 'CSRF Token', 'Encryption', 'Password Hashing'], 'a': 'CSRF Token'}
                ],
                'link': '#'
            },
            'advanced': {
                'desc': 'Performance, APIs, and Scalability.',
                'lessons': [
                    {'title': '1. Django Rest Framework', 'content': 'Build powerful Web APIs using DRF. Serializers convert data to JSON.'},
                    {'title': '2. Custom Middleware', 'content': 'Hook into Django request/response processing for logging, caching, or security.'},
                    {'title': '3. Caching & Performance', 'content': 'Use Redis or Memcached to speed up your application and reduce DB load.'},
                    {'title': '4. Deployment', 'content': 'Deploy with Gunicorn/Nginx. Manage static files and environment variables securely.'}
                ],
                'assessment': [
                    {'q': 'What tool is commonly used to build APIs in Django?', 'o': ['PyAPI', 'Django Rest Framework', 'Flask', 'Webber'], 'a': 'Django Rest Framework'},
                    {'q': 'Where do you configure third-party apps?', 'o': ['INSTALLED_APPS', 'MIDDLEWARE', 'DATABASES', 'LOGGING'], 'a': 'INSTALLED_APPS'}
                ],
                'link': '#'
            }
        },
        'javascript': {
            'beginner': {
                'desc': 'Learn the interactive language of the web.',
                'lessons': [
                    {'title': '1. Variables & Types', 'content': 'Use "let" and "const" for variables. Types include String, Number, Boolean, Object, and Array.'},
                    {'title': '2. DOM Manipulation', 'content': 'The DOM represents the page. Use document.getElementById() to select and modify elements.'},
                    {'title': '3. Event Handling', 'content': 'Make pages reactive with event listeners like "click", "submit", and "keydown".'},
                    {'title': '4. Basic Arrays', 'content': 'Arrays store ordered lists. Use methods like push(), pop(), and forEach().'}
                ],
                'assessment': [
                    {'q': 'How do you select an element by ID?', 'o': ['select()', 'getId()', 'getElementById()', 'find()'], 'a': 'getElementById()'},
                    {'q': 'Which keyword is for constant variables?', 'o': ['var', 'let', 'const', 'fix'], 'a': 'const'}
                ],
                'link': '#'
            },
            'intermediate': {
                'desc': 'Modern JS: ES6+, Promises, and APIs.',
                'lessons': [
                    {'title': '1. Arrow Functions', 'content': 'Concise syntax for functions: (x) => x * x. Useful for callbacks.'},
                    {'title': '2. Promises & Fetch', 'content': 'Handle asynchronous tasks. Use the Fetch API to get data from servers.'},
                    {'title': '3. Destructuring', 'content': 'Extract values from objects and arrays easily. const { name } = user;'},
                    {'title': '4. Prototype Inheritence', 'content': 'Understand how objects inherit properties in the JS engine.'}
                ],
                'assessment': [
                    {'q': 'What does "fetch()" return?', 'o': ['A string', 'A Promise', 'An object', 'An error'], 'a': 'A Promise'},
                    {'q': 'What is the syntax for an arrow function?', 'o': ['x -> x', 'x => x', 'function(x)', 'def x:'], 'a': 'x => x'}
                ],
                'link': '#'
            },
            'advanced': {
                'desc': 'Frontend frameworks and Node.js.',
                'lessons': [
                    {'title': '1. Async/Await', 'content': 'The modern way to write async code that looks synchronous and is easy to read.'},
                    {'title': '2. Modern Tooling', 'content': 'Learn about NPM, Webpack, and Vite for building professional projects.'},
                    {'title': '3. React Foundations', 'content': 'Introduction to component-based UI development with Hooks (useState, useEffect).'},
                    {'title': '4. Node.js Basics', 'content': 'Running JavaScript on the server. Introduction to Express.js framework.'}
                ],
                'assessment': [
                    {'q': 'Which keyword is used to wait for a Promise?', 'o': ['wait', 'await', 'stop', 'pause'], 'a': 'await'},
                    {'q': 'What is NPM used for?', 'o': ['Writing CSS', 'Managing packages', 'Hosting sites', 'Compiling Python'], 'a': 'Managing packages'}
                ],
                'link': '#'
            }
        }
    }

    missing_skills_list = []
    
    if resume_data and resume_data.missing_skills:
        skills_raw = [s.strip().lower() for s in resume_data.missing_skills.split(',') if s.strip()]
        for s in skills_raw:
            if s in skill_map:
                missing_skills_list.append({
                    'name': s.capitalize(),
                    'levels_json': json.dumps(skill_map[s])
                })


    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()
            
            score, feedback, found, missing = evaluate_resume(resume.file.path)
            resume.score = score
            resume.feedback = feedback
            resume.missing_skills = missing
            resume.save()
            
            resume_data = resume
            skills_raw = [s.strip().lower() for s in resume.missing_skills.split(',') if s.strip()]
            missing_skills_list = []
            for s in skills_raw:
                if s in skill_map:
                    missing_skills_list.append({
                        'name': s.capitalize(),
                        'levels_json': json.dumps(skill_map[s])
                    })
            
            request.session['last_resume_id'] = resume.id
            return redirect('home')

    else:
        form = ResumeUploadForm()

    return render(request, 'home.html', {
        'form': form,
        'resume': resume_data,
        'missing_skills': missing_skills_list
    })

def logout_view(request):
    logout(request)
    return redirect('registration')

def evaluate_resume(file_path):
    # Expanded company requirement skills
    required_skills = {
        'python': 'https://www.learnpython.org/',
        'django': 'https://docs.djangoproject.com/en/stable/intro/tutorial01/',
        'javascript': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide',
        'html': 'https://www.w3schools.com/html/',
        'css': 'https://web.dev/learn/css/',
        'sql': 'https://www.sqlitetutorial.net/',
        'react': 'https://react.dev/learn',
        'node': 'https://nodejs.org/en/learn/getting-started/introduction',
        'aws': 'https://aws.amazon.com/getting-started/',
        'docker': 'https://docs.docker.com/get-started/',
        'mongodb': 'https://www.mongodb.com/docs/manual/introduction/',
        'git': 'https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control',
        'rest api': 'https://restfulapi.net/',
        'machine learning': 'https://www.coursera.org/learn/machine-learning'
    }
    
    # Extract text from PDF
    text = ""
    try:
        if file_path.endswith('.pdf'):
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text.lower()
        else:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                text = f.read().lower()
    except Exception as e:
        print(f"Error parsing file: {e}")
        return 0, "Error parsing file. Please ensure it is a valid PDF or Text file.", "", ""

    # Scoring logic
    found_skills = [skill for skill in required_skills.keys() if skill in text]
    missing_skills = [skill for skill in required_skills.keys() if skill not in text]
    
    total_skills = len(required_skills)
    score = int((len(found_skills) / total_skills) * 100)
    
    feedback = f"Analysis complete! You matched {len(found_skills)} out of {total_skills} key technical competencies."
    
    if score >= 80:
        feedback += " Excellent! Your profile perfectly aligns with our high-end requirements. Expect a call soon."
    elif score >= 50:
        feedback += " Strong profile, but matching a few more skills could make you a top-tier candidate."
    else:
        feedback += " We've identified some core areas for growth. Don't worry—we've provided resources to help you bridge these gaps."
        
    return score, feedback, ", ".join(found_skills), ", ".join(missing_skills)
