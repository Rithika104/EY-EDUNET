import os
import re

# Spacy model will be loaded lazily
nlp = None

def get_nlp():
    global nlp
    if nlp is None:
        import spacy
        try:
            nlp = spacy.load("en_core_web_sm")
        except:
            os.system("python -m spacy download en_core_web_sm")
            nlp = spacy.load("en_core_web_sm")
    return nlp

def extract_text_from_pdf(pdf_path):
    from PyPDF2 import PdfReader
    text = ""
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            text += page.extract_text()
    except Exception as e:
        print(f"Error extracting PDF: {e}")
    return text

def extract_text_from_docx(docx_path):
    from docx import Document
    text = ""
    try:
        doc = Document(docx_path)
        for para in doc.paragraphs:
            text += para.text + "\n"
    except Exception as e:
        print(f"Error extracting DOCX: {e}")
    return text

def evaluate_resume(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    if ext == '.pdf':
        text = extract_text_from_pdf(file_path)
    elif ext == '.docx':
        text = extract_text_from_docx(file_path)
    else:
        return 0, "", "", ""

    # Curated internal curriculum with detailed information (No external links)
    skill_resources = {
        "python": {
            "beginner": {"topic": "Variables, Loops, Data Types", "info": "Master basic syntax, indentation rules, core data structures like lists/dicts, and control flow logic including if-statements and while loops."},
            "intermediate": {"topic": "OOPs & Exception Handling", "info": "Deep dive into Classes, Objects, Inheritance, and Encapsulation. Learn structured error handling with try-except blocks and file I/O operations."},
            "advance": {"topic": "Decorators & Generators", "info": "Understand advanced memory management, decorators for meta-programming, context managers, and high-performance generator functions."}
        },
        "django": {
            "beginner": {"topic": "MVT & Models", "info": "Set up your first project, understand the Model-View-Template architecture, create database schemas, and handle basic URL routing."},
            "intermediate": {"topic": "Generic Views & Auth", "info": "Streamline code with Class-Based Views, implement robust user authentication systems, and work with Django's built-in Admin interface."},
            "advance": {"topic": "DRF & Custom Middleware", "info": "Architect RESTful APIs with Django Rest Framework, write custom middleware for security, and optimize query performance with select_related."}
        },
        "javascript": {
            "beginner": {"topic": "DOM & ES6 Basics", "info": "Learn how to manipulate the DOM, handle user events, and master ES6 features like arrow functions, destructuring, and template literals."},
            "intermediate": {"topic": "Promises & Async/Await", "info": "Master asynchronous programming, fetch data from external APIs, and understand the event loop and callback queue mechanics."},
            "advance": {"topic": "Closures & Performance", "info": "Deep dive into lexical scoping, closures, prototype-based inheritance, and memory management for large-scale web applications."}
        },
        "react": {
            "beginner": {"topic": "JSX & useState", "info": "Build components using JSX, manage local component state with hooks, and understand the unidirectional data flow pattern."},
            "intermediate": {"topic": "Context API & Effects", "info": "Manage global state without prop-drilling, handle side-effects with useEffect, and build custom reusable hooks."},
            "advance": {"topic": "SSR & Performance", "info": "Implement Server-Side Rendering, work with React Server Components, and optimize re-renders using useMemo and useCallback."}
        },
        "node.js": {
            "beginner": {"topic": "NPM & Modules", "info": "Understand the Node runtime, manage dependencies with NPM, and learn the CommonJS and ES6 module systems."},
            "intermediate": {"topic": "Express & Middleware", "info": "Build scalable web servers using Express, implement custom middleware for logging/security, and handle multipart file uploads."},
            "advance": {"topic": "Streams & Microservices", "info": "Handle massive data with Streams and Buffers, architect microservices using message brokers, and implement process clustering."}
        },
        "mongodb": {
            "beginner": {"topic": "NoSQL & CRUD", "info": "Understand document-based storage, perform basic CRUD operations, and learn schema-less design principles."},
            "intermediate": {"topic": "Aggregation & Indexes", "info": "Master the Aggregation Pipeline for complex data analysis and implement indexing strategies for high-speed queries."},
            "advance": {"topic": "Replicas & Sharding", "info": "Ensure high availability with Replica Sets and implement horizontal scaling through database sharding."}
        },
        "aws": {
            "beginner": {"topic": "EC2, S3, IAM", "info": "Deploy virtual servers (EC2), manage cloud storage (S3), and implement granular access control with IAM policies."},
            "intermediate": {"topic": "Lambda & DynamoDB", "info": "Build event-driven serverless applications with AWS Lambda and integrate with highly scalable NoSQL DynamoDB tables."},
            "advance": {"topic": "CloudFormation & VPC", "info": "Automate infrastructure with Infrastructure-as-code (CloudFormation) and design secure VPC networking architectures."}
        },
        "typescript": {
            "beginner": {"topic": "Static Types & Interfaces", "info": "Add type safety to your JS code, define structured data with Interfaces, and work with Enums for cleaner logic."},
            "intermediate": {"topic": "Generics & Unions", "info": "Build reusable and flexible components using Generics and handle complex data types with Union and Intersection types."},
            "advance": {"topic": "Utility Types & Config", "info": "Master advanced utility types like Pick/Partial, implement custom decorators, and optimize the TS compiler configuration."}
        },
        "machine learning": {
            "beginner": {"topic": "Regression & KNN", "info": "Introduction to Supervised Learning, mastering Linear Regression, and implementing the K-Nearest Neighbors classifier."},
            "intermediate": {"topic": "Random Forests & SVM", "info": "Build ensemble models with Random Forests, understand Support Vector Machines, and implement model cross-validation."},
            "advance": {"topic": "Neural Networks", "info": "Deep dive into Deep Learning architectures, building neural networks with TensorFlow/PyTorch, and mastering Backpropagation."}
        },
        "docker": {
            "beginner": {"topic": "Images & Containers", "info": "Learn to containerize applications, write custom Dockerfiles, and manage image versions in registries."},
            "intermediate": {"topic": "Docker Compose", "info": "Orchestrate multi-container applications (DB, API, Web) using Docker Compose and manage shared network/volumes."},
            "advance": {"topic": "K8s Orchestration", "info": "Scale containers globally, manage deployments with Kubernetes pods, and implement automated self-healing clusters."}
        }
    }
    
    text_lower = text.lower()
    found_skills = []
    missing_skills_list = []

    for skill in skill_resources.keys():
        if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
            found_skills.append(skill.upper() if len(skill) <= 3 else skill.title())
        else:
            missing_skills_list.append(skill)

    score = int((len(found_skills) / len(skill_resources)) * 100)
    
    missing_skills_str = ", ".join([s.upper() if len(s) <= 3 else s.title() for s in missing_skills_list])
    
    recommendations = ""
    if missing_skills_list:
        recommendations = "Master your missing skills with our comprehensive internal curriculum:<br><br>"
        for skill in missing_skills_list:
            res = skill_resources.get(skill)
            if not res: continue
            
            skill_name = skill.upper() if len(skill) <= 3 else skill.title()
            recommendations += f"<div class='mb-4 p-3 rounded' style='background: rgba(255,255,255,0.03); border-left: 3px solid var(--secondary-accent);'>"
            recommendations += f"<h6 class='fw-bold mb-3 text-info'>{skill_name} Learning Guide</h6>"
            
            # Level links
            recommendations += f"<div class='d-flex flex-wrap gap-2'>"
            
            # Beginner
            recommendations += f"<div class='flex-grow-1 p-2 rounded text-center' style='background: rgba(25, 135, 84, 0.1); border: 1px solid rgba(25, 135, 84, 0.2);'>"
            recommendations += f"  <span class='badge bg-success mb-2'>Beginner Level</span><br>"
            recommendations += f"  <h6 class='small fw-bold mb-3 text-white'>Focus: {res['beginner']['topic']}</h6>"
            recommendations += f"  <p class='small text-white-50 mb-3' style='font-size: 0.7rem; line-height: 1.3;'>{res['beginner']['info']}</p>"
            recommendations += f"  <a href='/learning/{skill}/beginner/' class='btn btn-sm btn-success w-100 fw-bold'>Select Level</a>"
            recommendations += f"</div>"
            
            # Intermediate
            recommendations += f"<div class='flex-grow-1 p-2 rounded text-center' style='background: rgba(255, 193, 7, 0.1); border: 1px solid rgba(255, 193, 7, 0.2);'>"
            recommendations += f"  <span class='badge bg-warning text-dark mb-2'>Intermediate Level</span><br>"
            recommendations += f"  <h6 class='small fw-bold mb-3 text-white'>Focus: {res['intermediate']['topic']}</h6>"
            recommendations += f"  <p class='small text-white-50 mb-3' style='font-size: 0.7rem; line-height: 1.3;'>{res['intermediate']['info']}</p>"
            recommendations += f"  <a href='/learning/{skill}/intermediate/' class='btn btn-sm btn-warning w-100 fw-bold text-dark'>Select Level</a>"
            recommendations += f"</div>"
            
            # Advanced
            recommendations += f"<div class='flex-grow-1 p-2 rounded text-center' style='background: rgba(220, 53, 69, 0.1); border: 1px solid rgba(220, 53, 69, 0.2);'>"
            recommendations += f"  <span class='badge bg-danger mb-2'>Advanced Level</span><br>"
            recommendations += f"  <h6 class='small fw-bold mb-3 text-white'>Focus: {res['advance']['topic']}</h6>"
            recommendations += f"  <p class='small text-white-50 mb-3' style='font-size: 0.7rem; line-height: 1.3;'>{res['advance']['info']}</p>"
            recommendations += f"  <a href='/learning/{skill}/advance/' class='btn btn-sm btn-danger w-100 fw-bold'>Select Level</a>"
            recommendations += f"</div>"
            
            recommendations += f"</div>"
            recommendations += f"</div>"
        recommendations += "<br><div class='alert alert-info py-3 text-center'>"
        recommendations += "<strong>Follow this roadmap to bridge your skill gaps and advance your career!</strong><br>"
        recommendations += "<small>Your personalized path to becoming an Industry Expert.</small></div>"

    return score, ", ".join(found_skills), missing_skills_str, recommendations



