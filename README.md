# Cyberbullying Aware Social Media Platform

A Django-based social network where users can register, log in, create posts, like content, receive notifications, and interact through comments.  
Comments containing bullying or abusive language are automatically **struck through** instead of displayed normally, promoting safer conversations online.

## What this really does
- Users can sign up, authenticate, and connect with each other
- Create posts, like posts, and get real-time style notifications
- Comment on posts and view alerts when someone interacts with your content
- Detect cyberbullying comments using a trained ML pipeline
- Bullying comments are shown with a strike effect to discourage harmful speech

## ML model files used for bullying detection
The project includes pre-trained models stored in:

```
model_files/
 ├── CountVectorizer.joblib
 ├── naive_model.joblib
 ├── tfidf_transformer.joblib
```

These models are loaded inside the Django app to classify comments before rendering.

## Core features
- User registration and login system
- Follow / connect with other authors
- Post creation, likes, and notifications
- Comment moderation with cyberbullying detection
- Notification panel for likes, follows, and comments

## Tech stack
- Backend: Django, Django ORM, Python
- Frontend: Django templates (can be extended to React later)
- ML: Scikit-learn models saved with joblib
- Database: SQLite / PostgreSQL (configurable)
- Deployment ready structure without virtual environment committed

## Setup guide
1. Clone the repo
```
git clone <repo-url>
cd Cyberbullying-social-media-platform
```

2. Create virtual environment locally
```
python -m venv env
source env/bin/activate  # Windows: env\Scripts\activate
```

3. Install dependencies
```
pip install -r requirements.txt
```

4. Run migrations and start server
```
python manage.py migrate
python manage.py runserver
```

## Important notes
- `env/` is ignored using `.gitignore` and not committed
- ML model files should stay inside `model_files/` and must not exceed GitHub limits
- Retrain or replace models anytime without breaking app logic

## Future scope
- AI flagging system for repeated bullying users
- Dashboard for toxicity analytics
- API support using Django Rest Framework
- Mobile app extension using Flutter or React Native

---

Built to encourage awareness, not censorship. The strike effect keeps context while reducing harm.