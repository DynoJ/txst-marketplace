from flask import render_template,  redirect, url_for, session
from ganymede_marketplace import app
from .Users.users_route import users_blueprint
from .Profile.profile_route import profile_bp
from .Support.support_route import support_blueprint
from .Messaging.messaging_route import messaging_bp
from .Post.post_route import posts_bp

@app.route('/', methods=['GET', 'POST'])
def launch():
    uid = session.get('uid')
    if uid:  
        return redirect(url_for('home'))
    return render_template('Launch/launch.html')

@app.route('/home')
def home():
    uid = session.get('uid')
    if not uid:
        return redirect(url_for('launch'))
    return redirect(url_for('posts.marketplace'))

app.register_blueprint(users_blueprint)
app.register_blueprint(profile_bp)
app.register_blueprint(posts_bp)
app.register_blueprint(support_blueprint)
app.register_blueprint(messaging_bp)