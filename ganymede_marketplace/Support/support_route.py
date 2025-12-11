import os
from flask import render_template, request, flash, Blueprint
from flask_mail import Message, Mail
from dotenv import load_dotenv
from ganymede_marketplace import app
from .support_form import SupportForm
from ..Users.users_route import verification_required

# Load environment variables from .env file
load_dotenv()

# Set up mail configuration using environment variables
mail_user_name = os.getenv('GMAIL_USER_NAME')
mail_app_password = os.getenv('GMAIL_APP_PASSWORD')

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = mail_user_name
app.config['MAIL_PASSWORD'] = mail_app_password
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True

mail = Mail(app)


support_blueprint = Blueprint('support', __name__)


@support_blueprint.route('/support', methods=['GET', 'POST'])
@verification_required
def support():
    form = SupportForm(request.form)
    
    if request.method == 'POST':
        if form.validate():
            user_email = form.email.data
            message_body = form.message.data

            msg = Message("Support Request", sender=mail_user_name, recipients=[mail_user_name])
            msg.body = f"Support message from {user_email}:\n\n{message_body}"
            
            try:
                mail.send(msg)
                flash('Your support request has been sent successfully!', 'success')
                return render_template('support.html', success=True, form=form)
            except Exception as e:
                flash(f'Failed to send the message: {str(e)}', 'danger')
                return render_template('support.html', form=form)
        else:
            return render_template('Support/support.html', form=form)
    
    return render_template('Support/support.html', form=form)
