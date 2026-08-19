# Mini BME-Hub 设计简报

## 1. 数据库 E-R 设计

```text
User
- id (PK)
- username
- password
- role
- real_name
- token

Device
- id (PK)
- name
- status
- calibration_date
- department
- model
- description

PhysiologicalRecord
- id (PK)
- patient_id (FK -> User.id)
- signal_type
- sample_rate
- values
- csv_file
- created_at

Appointment
- id (PK)
- device_id (FK -> Device.id)
- doctor_id (FK -> User.id)
- start_time
- end_time
- status
- created_at
```

关系说明：
- 一个用户可能是患者、医生或管理员；患者拥有多条生理信号记录。
- 一条生理信号记录对应一个患者。
- 一台设备可以被多个医生预约，但同一时间段不能重复预约。
- 每条预约都绑定设备和医生，便于查询预约日志。

## 2. 业务流程设计

1. 登录
   - 用户输入用户名与密码。
   - 后端校验用户名和密码。
   - 返回角色信息和 token。

2. 患者视角
   - 只能访问自己对应 patient_id 的生理记录。
   - 可查看医生出诊时间表。
   - 可上传 CSV 文件并保存。

3. 医生视角
   - 查看所有患者信息与最近信号记录。
   - 查看设备台账状态。
   - 提交预约，后端进行时间冲突检测。

4. 管理员视角
   - 增删改查用户账号。
   - 增删改查设备信息。
   - 维护实际设备状态和校准记录。
