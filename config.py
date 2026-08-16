import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    db_url = os.environ.get('DATABASE_URL')
    if db_url and db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)
        
    SQLALCHEMY_DATABASE_URI = db_url or \
        'mysql+pymysql://root:@localhost:3306/poultryconnect'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Other settings
    FLASK_APP = "run.py"
    FLASK_ENV = os.environ.get('FLASK_ENV') or 'development'
