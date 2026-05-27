from flask_wtf import FlaskForm
from wtforms import DateField, DateTimeLocalField, FloatField, PasswordField, SelectField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange


class RegisterForm(FlaskForm):
    name = StringField("Username", validators=[DataRequired(), Length(min=2, max=120)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=255)])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=8, max=100)])
    confirm_password = PasswordField(
        "Confirm Password", validators=[DataRequired(), EqualTo("password", message="Passwords must match")]
    )
    role = SelectField("Role", choices=[("operator", "Operator"), ("auditor", "Auditor"), ("admin", "Admin")], default="operator")
    submit = SubmitField("Create Account")


class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=255)])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=8, max=100)])
    submit = SubmitField("Continue")


class DutyRecordForm(FlaskForm):
    crew_id = StringField("Crew ID", validators=[DataRequired(), Length(max=50)])
    flight_number = StringField("Flight Number", validators=[DataRequired(), Length(max=50)])
    duty_start_time = DateTimeLocalField("Duty Start Time", validators=[DataRequired()], format="%Y-%m-%dT%H:%M")
    duty_end_time = DateTimeLocalField("Duty End Time", validators=[DataRequired()], format="%Y-%m-%dT%H:%M")
    rest_hours = FloatField("Rest Hours", validators=[DataRequired(), NumberRange(min=0)])
    duty_date = DateField("Duty Date", validators=[DataRequired()], format="%Y-%m-%d")
    submit = SubmitField("Submit Duty Record")
