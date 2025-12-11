import sys 
import os
import firebase_admin
#import redis
from flask_login import LoginManager
from firebase_admin import credentials, firestore, storage
sys.dont_write_bytecode = True
from flask import Flask, render_template
#from flask_limiter import Limiter
#from redis import Redis
#from flask_limiter.util import get_remote_address
#from limits.storage import RedisStorage


cred = credentials.Certificate('ganymede_marketplace/ganymede-marketplace-3b56b-firebase-adminsdk-v12ux-5d450a1c0e.json')
firebase_admin.initialize_app(cred, {
    'storageBucket': 'ganymede-marketplace-3b56b.appspot.com'
})

db = firestore.client()
bucket = storage.bucket()
app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), 'templates'))

app.secret_key = 'development key'
app.config['SECRET_KEY']='LongAndRandomSecretKey'
#app.config['RATELIMIT_STORAGE_URL'] = "redis://localhost:6379/0"

#redis_client = Redis(host='localhost', port=6379, db=0)
#limiter = Limiter(
#    key_func=get_remote_address,
#    app=app,
#    default_limits=["2000 per day", "500 per hour"],
#    storage_uri="redis://localhost:6379/0"
#)


#limiter.init_app(app)


login_manager = LoginManager()
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.get(user_id)

#@app.errorhandler(429)
#def ratelimit_error(e):
    #return render_template('Error/429.html'), 429

# Import the routes after the app is initialized
from ganymede_marketplace import routes