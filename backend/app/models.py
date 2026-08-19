from flask_sqlalchemy import SQLAlchemy
from datetime import datetime


db = SQLAlchemy()


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(30), nullable=False, default='patient')
    real_name = db.Column(db.String(80), nullable=False)
    token = db.Column(db.String(200), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def serialize(self):
        return {
            'id': self.id,
            'username': self.username,
            'password': self.password,
            'role': self.role,
            'real_name': self.real_name,
            'token': self.token,
        }


class Device(db.Model):
    __tablename__ = 'devices'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    status = db.Column(db.String(40), nullable=False, default='online')
    calibration_date = db.Column(db.String(30), nullable=False, default='2025-01-01')
    department = db.Column(db.String(80), nullable=False, default='ICU')
    model = db.Column(db.String(80), nullable=False, default='Model-A')
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def serialize(self):
        return {
            'id': self.id,
            'name': self.name,
            'status': self.status,
            'calibration_date': self.calibration_date,
            'department': self.department,
            'model': self.model,
            'description': self.description,
        }


class PhysiologicalRecord(db.Model):
    __tablename__ = 'physiological_records'

    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, nullable=False)
    signal_type = db.Column(db.String(30), nullable=False, default='ECG')
    sample_rate = db.Column(db.Integer, nullable=False, default=250)
    values = db.Column(db.Text, nullable=False)
    csv_file = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def serialize(self):
        return {
            'id': self.id,
            'patient_id': self.patient_id,
            'signal_type': self.signal_type,
            'sample_rate': self.sample_rate,
            'values': self.values,
            'csv_file': self.csv_file,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
        }


class Appointment(db.Model):
    __tablename__ = 'appointments'

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.Integer, nullable=False)
    doctor_id = db.Column(db.Integer, nullable=False)
    start_time = db.Column(db.String(40), nullable=False)
    end_time = db.Column(db.String(40), nullable=False)
    status = db.Column(db.String(30), default='booked')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def serialize(self):
        return {
            'id': self.id,
            'device_id': self.device_id,
            'doctor_id': self.doctor_id,
            'start_time': self.start_time,
            'end_time': self.end_time,
            'status': self.status,
        }
