# 🚀 Django Blog Website

A complete, production-ready blog platform built with Django 4.2, featuring user authentication, rich text editing, SEO optimization, and social engagement features.

![Django](https://img.shields.io/badge/Django-4.2.7-green.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### 🔐 User Management
- User registration and authentication
- User profiles with post listings
- Secure password handling

### 📝 Blog Management
- Full CRUD operations for blog posts
- Rich text editor (CKEditor) with image upload
- Draft and published post status
- SEO-friendly URLs with auto-generated slugs
- Featured image support
- Categories and tags system

### 🎨 User Experience
- Responsive design (Bootstrap 5)
- Search functionality (title, content, tags)
- Pagination on all listing pages
- Like system with AJAX
- Comment system with moderation
- Related posts suggestions

### 🛠️ Admin Panel
- Fully customized Django admin
- Rich text editor in admin
- Bulk actions for comments
- Advanced filtering and search

## 📋 Requirements

- Python 3.8 or higher
- pip (Python package installer)

## ⚡ Quick Start

```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run migrations
python manage.py migrate

# 4. Create admin user
python manage.py createsuperuser

# 5. Start server
python manage.py runserver
```

**Access the application:**
- 🌐 Website: http://127.0.0.1:8000/
- 🔧 Admin Panel: http://127.0.0.1:8000/admin/

## 📚 Documentation

- **[Quick Start Guide](QUICKSTART.md)** - Get started in 5 minutes
- **[Setup Instructions](SETUP_INSTRUCTIONS.md)** - Detailed installation guide
- **[Features Documentation](FEATURES.md)** - Complete feature list
- **[Testing Guide](TESTING_GUIDE.md)** - How to test all features
- **[Database Schema](DATABASE_MODEL_DIAGRAM.md)** - Database model diagram
- **[Architecture](ARCHITECTURE.md)** - System architecture overview
- **[Project Summary](PROJECT_SUMMARY.md)** - Complete project overview

## 🏗️ Project Structure

```
blogproject/
├── 📄 manage.py                    # Django management script
├── 📄 requirements.txt             # Python dependencies
├── 📁 blogproject/                 # Main project configuration
│   ├── settings.py                # Project settings
│   ├── urls.py                    # Main URL routing
│   └── wsgi.py                    # WSGI configuration
├── 📁 blog/                        # Blog application
│   ├── models.py                  # Post, Category, Comment, Like models
│   ├── views.py                   # View functions
│   ├── forms.py                   # Forms
│   ├── admin.py                   # Admin customization
│   └── templates/blog/            # Blog templates
├── 📁 accounts/                    # User accounts application
│   ├── views.py                   # Authentication views
│   ├── forms.py                   # User forms
│   └── templates/accounts/        # Account templates
└── 📁 static/                      # Static files (CSS, JS, images)
```

## 🗄️ Database Models

- **User** - Django's built-in user model
- **Category** - Blog post categories
- **Post** - Blog posts with rich content
- **Comment** - User comments on posts
- **Like** - User likes on posts
- **Tag** - Post tags (via django-taggit)

See [Database Model Diagram](DATABASE_MODEL_DIAGRAM.md) for detailed schema.

## 🎯 Key Features Implemented

✅ User authentication (Signup, Login, Logout)  
✅ CRUD operations for blog posts  
✅ Rich text editor (CKEditor)  
✅ SEO-friendly URLs with slugs  
✅ Pagination (home, blog, categories, tags, profiles)  
✅ Categories and tags system  
✅ Search functionality  
✅ Image uploads  
✅ Like system (AJAX)  
✅ Comment system with moderation  
✅ User profiles  
✅ Responsive design (Bootstrap 5)  
✅ Full Django admin panel  
✅ SQLite database  

## 🔧 Technology Stack

- **Backend**: Django 4.2.7, Python 3.8+
- **Database**: SQLite (easily switchable to PostgreSQL/MySQL)
- **Frontend**: Bootstrap 5, Font Awesome 6, JavaScript
- **Rich Text**: django-ckeditor 6.7.0
- **Tagging**: django-taggit 5.0.1
- **Images**: Pillow 10.1.0

## 📖 Usage Examples

### Creating a Blog Post

1. Login to the website
2. Click "New Post" in the navigation
3. Fill in the title, content, category, and tags
4. Upload a featured image (optional)
5. Add SEO metadata (optional)
6. Choose "Published" status
7. Click "Save Post"

### Managing Content via Admin

1. Go to http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. Manage posts, categories, tags, comments, and users
4. Use filters and search to find content
5. Bulk approve/disapprove comments

## 🧪 Testing

Run the verification script to check installation:

```bash
python verify_installation.py
```

See [Testing Guide](TESTING_GUIDE.md) for comprehensive testing instructions.

## 🔒 Security Features

- CSRF protection on all forms
- XSS protection (auto-escaping)
- SQL injection protection (Django ORM)
- Secure password hashing
- Login required decorators
- Permission checks

## 🚀 Deployment

For production deployment:

1. Change `SECRET_KEY` in settings.py
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS`
4. Use production database (PostgreSQL recommended)
5. Set up static file serving (Nginx/Apache)
6. Configure HTTPS
7. Set up email backend

## 📝 License

MIT License - Feel free to use this project for learning or commercial purposes.

## 🤝 Contributing

This is a complete project template. Feel free to fork and customize for your needs.

## 📧 Support

For issues or questions:
- Check the [Setup Instructions](SETUP_INSTRUCTIONS.md)
- Review the [Testing Guide](TESTING_GUIDE.md)
- Consult Django documentation: https://docs.djangoproject.com/

## 🎓 Learning Resources

This project demonstrates:
- Django project structure and best practices
- Model relationships (One-to-Many, Many-to-Many)
- User authentication and authorization
- Form handling and validation
- Template inheritance
- Static and media file handling
- Admin customization
- Third-party package integration
- AJAX with Django
- SEO optimization

## ⭐ Project Highlights

- **Complete**: All features fully implemented
- **Production-Ready**: Clean, secure, optimized code
- **Well-Documented**: Comprehensive documentation included
- **Extensible**: Easy to customize and extend
- **Modern**: Uses latest Django and Bootstrap versions
- **Responsive**: Works on all devices

---

**Ready to start blogging!** 🎉

For a quick start, see [QUICKSTART.md](QUICKSTART.md)




