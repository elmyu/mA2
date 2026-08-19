from flask import Blueprint, jsonify, request

from backend.app.services import (
    add_appointment,
    add_device,
    add_user,
    delete_device,
    delete_user,
    get_all_devices,
    get_all_patient_records,
    get_all_users,
    get_doctor_schedule,
    get_records_for_patient,
    get_user_by_token,
    list_appointments,
    login_user,
    save_uploaded_csv,
    update_device,
    update_user,
)

api_bp = Blueprint('api', __name__, url_prefix='/api')


@api_bp.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok', 'message': 'Mini BME-Hub backend running'})


@api_bp.route('/login', methods=['POST'])
def login():
    payload = request.get_json(silent=True) or {}
    user = login_user(payload.get('username', ''), payload.get('password', ''))
    if not user:
        return jsonify({'success': False, 'message': '用户名或密码错误'}), 401
    return jsonify({'success': True, 'user': user})


@api_bp.route('/profile', methods=['GET'])
def profile():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    user = get_user_by_token(token)
    if not user:
        return jsonify({'success': False, 'message': '未授权'}), 401
    return jsonify({'success': True, 'user': user.serialize()})


@api_bp.route('/users', methods=['GET'])
def list_users():
    return jsonify({'success': True, 'items': get_all_users()})


@api_bp.route('/users', methods=['POST'])
def create_user():
    payload = request.get_json(silent=True) or {}
    try:
        item = add_user(payload)
        return jsonify({'success': True, 'item': item})
    except ValueError as exc:
        return jsonify({'success': False, 'message': str(exc)}), 400


@api_bp.route('/users/<int:user_id>', methods=['PUT'])
def update_single_user(user_id):
    payload = request.get_json(silent=True) or {}
    try:
        item = update_user(user_id, payload)
        return jsonify({'success': True, 'item': item})
    except ValueError as exc:
        return jsonify({'success': False, 'message': str(exc)}), 400


@api_bp.route('/users/<int:user_id>', methods=['DELETE'])
def delete_single_user(user_id):
    try:
        result = delete_user(user_id)
        return jsonify({'success': True, 'result': result})
    except ValueError as exc:
        return jsonify({'success': False, 'message': str(exc)}), 400


@api_bp.route('/devices', methods=['GET'])
def list_devices():
    return jsonify({'success': True, 'items': get_all_devices()})


@api_bp.route('/devices', methods=['POST'])
def create_device_route():
    payload = request.get_json(silent=True) or {}
    try:
        item = add_device(payload)
        return jsonify({'success': True, 'item': item})
    except ValueError as exc:
        return jsonify({'success': False, 'message': str(exc)}), 400


@api_bp.route('/devices/<int:device_id>', methods=['PUT'])
def update_single_device(device_id):
    payload = request.get_json(silent=True) or {}
    try:
        item = update_device(device_id, payload)
        return jsonify({'success': True, 'item': item})
    except ValueError as exc:
        return jsonify({'success': False, 'message': str(exc)}), 400


@api_bp.route('/devices/<int:device_id>', methods=['DELETE'])
def delete_single_device(device_id):
    try:
        result = delete_device(device_id)
        return jsonify({'success': True, 'result': result})
    except ValueError as exc:
        return jsonify({'success': False, 'message': str(exc)}), 400


@api_bp.route('/patients', methods=['GET'])
def patient_records():
    patient_id = request.args.get('patientId')
    if patient_id:
        try:
            return jsonify({'success': True, 'items': get_records_for_patient(int(patient_id))})
        except ValueError:
            return jsonify({'success': False, 'message': '参数非法'}), 400
    return jsonify({'success': True, 'items': get_all_patient_records()})


@api_bp.route('/schedule', methods=['GET'])
def doctor_schedule():
    return jsonify({'success': True, 'items': get_doctor_schedule()})


@api_bp.route('/appointments', methods=['GET'])
def appointments():
    return jsonify({'success': True, 'items': list_appointments()})


@api_bp.route('/appointments', methods=['POST'])
def create_appointment_route():
    payload = request.get_json(silent=True) or {}
    try:
        item = add_appointment(payload)
        return jsonify({'success': True, 'item': item})
    except ValueError as exc:
        return jsonify({'success': False, 'message': str(exc)}), 400


@api_bp.route('/upload-csv', methods=['POST'])
def upload_csv():
    file_obj = request.files.get('file')
    patient_id = request.form.get('patient_id')
    if not patient_id:
        return jsonify({'success': False, 'message': '患者ID不能为空'}), 400
    try:
        item = save_uploaded_csv(file_obj, int(patient_id))
        return jsonify({'success': True, 'item': item})
    except ValueError as exc:
        return jsonify({'success': False, 'message': str(exc)}), 400
