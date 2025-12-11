import sys
sys.dont_write_bytecode = True

# Ensure you have the following installs:
# pip install flask-wtf
# pip install email_validator

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import InputRequired, Email, Length

class SupportForm(FlaskForm):
    email = StringField('Email', [InputRequired(), Email(message="Enter a valid email address.")])
    message = TextAreaField('Message', [InputRequired(), Length(min=10, message="Message should be at least 10 characters long.")])
    submit = SubmitField('Send Message')
