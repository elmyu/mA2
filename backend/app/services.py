import csv
import json
from datetime import datetime
from pathlib import Path

from backend.app.models import User, Device, PhysiologicalRecord, Appointment, db
from backend.config import UPLOADS_DIR


def build_demo_data():
    users = [
        {'username': 'admin', 'password': 'admin123', 'role': 'admin', 'real_name': '管理员'},
        {'username': 'doctor1', 'password': 'doctor123', 'role': 'doctor', 'real_name': '李医生'},
        {'username': 'doctor2', 'password': 'doctor123', 'role': 'doctor', 'real_name': '王医生'},
        {'username': 'patient1', 'password': 'patient123', 'role': 'patient', 'real_name': '张三'},
        {'username': 'patient2', 'password': 'patient123', 'role': 'patient', 'real_name': '李四'},
        {'username': 'patient3', 'password': 'patient123', 'role': 'patient', 'real_name': '赵六'},
    ]
    for item in users:
        existing = User.query.filter_by(username=item['username']).first()
        if not existing:
            user = User(**item)
            db.session.add(user)

    devices = [
        {'name': '监护仪 A-01', 'status': 'online', 'calibration_date': '2025-08-01', 'department': 'ICU', 'model': 'M100', 'description': '心电与血氧监测'},
        {'name': '超声机 B-03', 'status': 'calibrating', 'calibration_date': '2025-07-11', 'department': '影像', 'model': 'U500', 'description': '腹部超声诊断'},
        {'name': '呼吸机 C-02', 'status': 'fault', 'calibration_date': '2025-06-03', 'department': '呼吸科', 'model': 'R200', 'description': '机械通气支持'},
    ]
    for item in devices:
        existing = Device.query.filter_by(name=item['name']).first()
        if not existing:
            db.session.add(Device(**item))

    records = [
        {'patient_id': 4, 'signal_type': 'ECG', 'sample_rate': 250, 'values': json.dumps([0.12, 0.2, 0.41, 0.32, 0.44, 0.5, 0.53, 0.4, 0.28, 0.11, 0.02, -0.08, -0.02, 0.18, 0.35, 0.44, 0.31])},
        {'patient_id': 4, 'signal_type': 'PPG', 'sample_rate': 100, 'values': json.dumps([1.1, 1.5, 1.9, 2.3, 1.8, 1.2, 1.0, 1.3, 1.9, 2.4, 2.0, 1.8])},
        {'patient_id': 5, 'signal_type': 'ECG', 'sample_rate': 250, 'values': json.dumps([0.15, 0.26, 0.44, 0.36, 0.41, 0.59, 0.52, 0.47, 0.3, 0.14, 0.05, -0.04, 0.1, 0.26, 0.43, 0.52, 0.34])},
        {'patient_id': 6, 'signal_type': 'SpO2', 'sample_rate': 50, 'values': json.dumps([96, 97, 96, 98, 96, 95, 97, 98, 99, 97, 96, 95])},
    ]
    for item in records:
        exists = PhysiologicalRecord.query.filter_by(patient_id=item['patient_id'], signal_type=item['signal_type']).first()
        if not exists:
            db.session.add(PhysiologicalRecord(**item))

    appointments = [
        {'device_id': 1, 'doctor_id': 2, 'start_time': '2025-08-19T09:00:00', 'end_time': '2025-08-19T10:00:00', 'status': 'booked'},
        {'device_id': 2, 'doctor_id': 2, 'start_time': '2025-08-20T13:00:00', 'end_time': '2025-08-20T14:00:00', 'status': 'booked'},
    ]
    for item in appointments:
        existing = Appointment.query.filter_by(device_id=item['device_id'], start_time=item['start_time']).first()
        if not existing:
            db.session.add(Appointment(**item))

    db.session.commit()


def login_user(username: str, password: str):
    user = User.query.filter_by(username=username, password=password).first()
    if not user:
        return None
    token = f'{user.username}-{int(datetime.utcnow().timestamp())}'
    user.token = token
    db.session.commit()
    payload = user.serialize()
    payload['token'] = token
    return payload


def get_user_by_token(token: str):
    if not token:
        return None
    return User.query.filter_by(token=token).first()


def get_all_users():
    return [user.serialize() for user in User.query.order_by(User.id).all()]


def add_user(payload):
    username = (payload.get('username') or '').strip()
    real_name = (payload.get('real_name') or '').strip()
    password = payload.get('password') or '123456'
    role = payload.get('role') or 'patient'
    if not username or not real_name:
        raise ValueError('用户名和真实姓名不能为空')
    if User.query.filter_by(username=username).first():
        raise ValueError('用户名已存在')
    user = User(username=username, password=password, role=role, real_name=real_name)
    db.session.add(user)
    db.session.commit()
    return user.serialize()


def update_user(user_id: int, payload):
    user = User.query.get(user_id)
    if not user:
        raise ValueError('用户不存在')
    if payload.get('username'):
        user.username = payload['username']
    if payload.get('password'):
        user.password = payload['password']
    if payload.get('real_name'):
        user.real_name = payload['real_name']
    if payload.get('role'):
        user.role = payload['role']
    db.session.commit()
    return user.serialize()


def delete_user(user_id: int):
    user = User.query.get(user_id)
    if not user:
        raise ValueError('用户不存在')
    db.session.delete(user)
    db.session.commit()
    return {'deleted_id': user_id}


def get_all_devices():
    return [device.serialize() for device in Device.query.order_by(Device.id).all()]


def add_device(payload):
    device = Device(**{
        'name': payload.get('name'),
        'status': payload.get('status', 'online'),
        'calibration_date': payload.get('calibration_date', '2025-08-01'),
        'department': payload.get('department', 'ICU'),
        'model': payload.get('model', 'Model-A'),
        'description': payload.get('description', ''),
    })
    db.session.add(device)
    db.session.commit()
    return device.serialize()


def update_device(device_id: int, payload):
    device = Device.query.get(device_id)
    if not device:
        raise ValueError('设备不存在')
    for key, value in payload.items():
        if hasattr(device, key):
            setattr(device, key, value)
    db.session.commit()
    return device.serialize()


def delete_device(device_id: int):
    device = Device.query.get(device_id)
    if not device:
        raise ValueError('设备不存在')
    db.session.delete(device)
    db.session.commit()
    return {'deleted_id': device_id}


def get_doctor_schedule():
    return [
        {'doctor_id': 2, 'doctor_name': '李医生', 'day': '周一', 'time': '08:00-12:00'},
        {'doctor_id': 2, 'doctor_name': '李医生', 'day': '周三', 'time': '13:30-17:30'},
        {'doctor_id': 3, 'doctor_name': '王医生', 'day': '周二', 'time': '09:00-12:00'},
    ]


def get_records_for_patient(patient_id: int):
    records = PhysiologicalRecord.query.filter_by(patient_id=patient_id).order_by(PhysiologicalRecord.created_at.desc()).all()
    return [record.serialize() for record in records]


def get_all_patient_records():
    records = PhysiologicalRecord.query.order_by(PhysiologicalRecord.created_at.desc()).all()
    return [record.serialize() for record in records]


def list_appointments():
    return [appointment.serialize() for appointment in Appointment.query.order_by(Appointment.created_at.desc()).all()]


def add_appointment(payload):
    device_id = payload.get('device_id')
    doctor_id = payload.get('doctor_id')
    start_time = payload.get('start_time')
    end_time = payload.get('end_time')
    if not all([device_id, doctor_id, start_time, end_time]):
        raise ValueError('预约参数不完整')

    start_dt = datetime.fromisoformat(start_time)
    end_dt = datetime.fromisoformat(end_time)
    if end_dt <= start_dt:
        raise ValueError('结束时间必须晚于开始时间')

    overlapping = Appointment.query.filter_by(device_id=device_id).all()
    for item in overlapping:
        current_start = datetime.fromisoformat(item.start_time)
        current_end = datetime.fromisoformat(item.end_time)
        if start_dt < current_end and end_dt > current_start:
            raise ValueError('该设备在该时间段已有预约，无法重复预约')

    appointment = Appointment(device_id=device_id, doctor_id=doctor_id, start_time=start_time, end_time=end_time, status='booked')
    db.session.add(appointment)
    db.session.commit()
    return appointment.serialize()


def save_uploaded_csv(file_obj, patient_id: int):
    if file_obj is None:
        raise ValueError('未上传文件')
    suffix = Path(file_obj.filename).suffix.lower()
    if suffix not in {'.csv'}:
        raise ValueError('仅允许上传 csv 文件')

    safe_name = f'user_{patient_id}_{int(datetime.utcnow().timestamp())}{suffix}'
    save_path = UPLOADS_DIR / safe_name
    file_obj.save(save_path)

    rows = []
    with open(save_path, newline='', encoding='utf-8') as csv_file:
        reader = csv.reader(csv_file)
        for row in reader:
            rows.append(row)

    values = json.dumps(rows[:20])
    record = PhysiologicalRecord(
        patient_id=patient_id,
        signal_type='CSV',
        sample_rate=250,
        values=values,
        csv_file=str(save_path),
    )
    db.session.add(record)
    db.session.commit()
    return record.serialize()
