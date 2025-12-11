from flask import render_template, redirect, url_for, request, flash, session
from .users_form import RegistrationForm
from .users_form import LoginForm
from flask import Blueprint
from firebase_admin import firestore, auth
from flask_login import logout_user, login_required
#from ganymede_marketplace import limiter
from flask_mail import Mail, Message
from functools import wraps
import bcrypt
import secrets
import datetime
import os

users_blueprint = Blueprint('users', __name__)

db = firestore.client()
mail = Mail()

def verification_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        uid = session.get('uid')
        if not uid:
            return redirect(url_for('launch'))
            
        is_verified = session.get('is_verified', False)
        if not is_verified:
            return redirect(url_for('users.pending_verification'))
            
        return f(*args, **kwargs)
    return decorated_function

def generate_verification_token():
    return secrets.token_urlsafe(32)

def store_verification_token(user_id, token):
    token_data = {
        'token': token,
        'created_at': datetime.datetime.now(datetime.timezone.utc),
        'is_used': False
    }
    db.collection('verification_tokens').document(user_id).set(token_data)

def get_verification_token(user_id):
    token_doc = db.collection('verification_tokens').document(user_id).get()
    return token_doc.to_dict() if token_doc.exists else None

def send_verification_email(email, token):
    verification_url = url_for('users.verify_email', token=token, _external=True)
    mail_user_name = os.getenv('GMAIL_USER_NAME')
    
    msg = Message('Verify Your Ganymede Marketplace Email',
                 sender=mail_user_name,
                 recipients=[email])
    msg.body = f'''Welcome to Ganymede Marketplace!

Please verify your email by clicking on the following link:
{verification_url}

Best regards,
The Ganymede Marketplace Team
'''
    mail.send(msg)

@users_blueprint.route('/pending-verification')
def pending_verification():
    uid = session.get('uid')
    if not uid:
        return redirect(url_for('launch'))
        
    user_doc = db.collection('users').document(uid).get()
    if not user_doc.exists:
        session.pop('uid', None)
        session.pop('is_verified', None)
        return redirect(url_for('launch'))
        
    user_data = user_doc.to_dict()
    if user_data.get('is_verified', False):
        session['is_verified'] = True
        return redirect(url_for('home'))
        
    return render_template('Verification/pending_verification.html', email=user_data.get('email'))

@users_blueprint.route('/resend-verification', methods=['POST'])
def resend_verification():
    uid = session.get('uid')
    if not uid:
        return redirect(url_for('launch'))
        
    user_doc = db.collection('users').document(uid).get()
    if not user_doc.exists:
        session.pop('uid', None)
        session.pop('is_verified', None)
        return redirect(url_for('launch'))
        
    user_data = user_doc.to_dict()
    
    verification_token = generate_verification_token()
    store_verification_token(uid, verification_token)
    
    send_verification_email(user_data['email'], verification_token)
    
    flash('Verification email has been resent!', 'success')
    return redirect(url_for('users.pending_verification'))

@users_blueprint.route('/verify-email/<token>')
def verify_email(token):
    try:
        token_docs = db.collection('verification_tokens').where('token', '==', token).get()
        
        if not token_docs:
            flash('Invalid verification link', 'danger')
            return redirect(url_for('home'))
            
        token_doc = token_docs[0]
        user_id = token_doc.id
        token_data = token_doc.to_dict()
        
        # Tokens expire after 24 hrs
        created_at = token_data['created_at']
        if datetime.datetime.now(datetime.timezone.utc) - created_at > datetime.timedelta(hours=24):
            flash('Verification link has expired', 'danger')
            return redirect(url_for('home'))
        
        # Tokens can't be used twice
        if token_data['is_used']:
            flash('Verification link has already been used', 'danger')
            return redirect(url_for('home'))
        
        db.collection('users').document(user_id).update({
            'is_verified': True
        })
        
        token_doc.reference.update({
            'is_used': True
        })
        
        session['is_verified'] = True
        
        flash('Email verified successfully!', 'success')
        return redirect(url_for('home'))
        
    except Exception as e:
        flash('An error occurred during verification', 'danger')
        return redirect(url_for('home'))

@users_blueprint.route('/login', methods=['GET', 'POST'])
#@limiter.limit("10 per minute")
def login():
    form = LoginForm()

    if request.method == 'POST' and form.validate_on_submit():
        email = form.email.data
        password = form.password.data
        
        try:
            users_ref = db.collection('users')
            query = users_ref.where('email', '==', email).get()

            if not query:
                flash("Invalid email or password.", 'danger')
                return render_template('Login/login.html', form=form)

            user_data = query[0].to_dict()

            if bcrypt.checkpw(password.encode('utf-8'), user_data['password'].encode('utf-8')):
                session['uid'] = query[0].id  
                session['username'] = user_data['username']
                session['is_verified'] = user_data.get('is_verified', False)
                
                if not session['is_verified']:
                    flash('Please verify your email before accessing the marketplace.', 'warning')
                    return redirect(url_for('users.pending_verification'))
                
                flash('Logged in successfully!', 'success')
                return redirect(url_for('home'))
            else:
                flash("Invalid email or password.", 'danger')
        except Exception as e:
            flash(f"An error occurred: {str(e)}", 'danger')

    return render_template('Login/login.html', form=form)

@users_blueprint.route('/accountCreation', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()

    default_array = [0, 0, 0, 0, 0]
    default_average = 0

    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data
        username = form.username.data

        try:
            user = auth.create_user(email=email, password=password)

            verification_token = generate_verification_token()
            store_verification_token(user.uid, verification_token)

            hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
            user_data = {
                'username': username,
                'email': email,
                'password': hashed_password.decode('utf-8'),
                'post_ids': [],
                'wishlist': [],
                'is_verified': False,
                'created_at': datetime.datetime.now(datetime.timezone.utc)
            }
            db.collection('users').document(user.uid).set(user_data)

            session['uid'] = user.uid
            session['is_verified'] = False

            user_ref = db.collection('users').document(user.uid)

            user_ref.update({
                'average_rating': default_average,
                'bar_widths': default_array,
                'star_distribution': default_array,
                'review_count': 0
            })
            send_verification_email(email, verification_token)
            
            flash('Account created successfully! Please check your email to verify your account.', 'success')
            return redirect(url_for('users.pending_verification'))

        except Exception as e:
            print(f'Error creating user: {e}')
            flash(f'Error creating account: {str(e)}', 'danger')

    return render_template('AccountCreation/accountCreation.html', form=form)

@users_blueprint.route('/logout')
def logout():
    session.pop('uid', None)
    session.pop('username', None)
    session.pop('is_verified', None)  # Clear verification status
    logout_user()
    return redirect(url_for('launch'))