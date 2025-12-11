import sys
sys.dont_write_bytecode = True

# Ensure you have the following installs:
# pip install flask-wtf
# pip install email_validator

from flask_wtf import FlaskForm 
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Email, EqualTo, Length, ValidationError

class RegistrationForm(FlaskForm):
    username = StringField("Username", [
        InputRequired("Please enter your username."),
        Length(min=3, message="Username must be at least 3 characters long.")
    ])
    
    email = StringField("Email", [
        InputRequired("Please enter your email address."),
        Email(message="Please enter a valid email address."),
    ])
    
    password = PasswordField("Password", [
        InputRequired("Please enter a password."),
        Length(min=6, message="Password should be at least 6 characters long.")
    ])
    
    confirm_password = PasswordField("Confirm Password", [
        InputRequired("Please confirm your password."),
        EqualTo('password', message="Passwords must match.")
    ])
    
    submit = SubmitField("Register")

    def validate_email(self, email):
      if not email.data.endswith('@txstate.edu'):
        raise ValidationError("Email must be a @txstate.edu address.")
class LoginForm(FlaskForm):
    email = StringField('Email', validators=[InputRequired(), Email(message='Enter a valid email')])
    password = PasswordField('Password', validators=[InputRequired()])
    submit = SubmitField('Login')