# Mini BME-Hub 接口设计

## 1. 登录与认证

- POST `/api/login`
  - 参数：`username`, `password`
  - 返回：`success`, `user`

- GET `/api/profile`
  - 依赖 `Authorization: Bearer <token>`
  - 返回当前登录用户信息

## 2. 用户管理

- GET `/api/users`
  - 获取所有用户列表

- POST `/api/users`
  - 新增用户

- PUT `/api/users/<user_id>`
  - 更新用户信息

- DELETE `/api/users/<user_id>`
  - 删除用户

## 3. 设备管理

- GET `/api/devices`
  - 获取所有设备列表

- POST `/api/devices`
  - 新增设备

- PUT `/api/devices/<device_id>`
  - 修改状态或校准日期

- DELETE `/api/devices/<device_id>`
  - 删除设备

## 4. 生理数据

- GET `/api/patients?patientId=<id>`
  - 获取某患者的记录

- GET `/api/patients`
  - 获取全部患者记录

- POST `/api/upload-csv`
  - 参数：`patient_id`, `file`
  - 作用：保存 CSV 文件并记录到数据库

## 5. 预约管理

- GET `/api/appointments`
  - 获取预约记录

- POST `/api/appointments`
  - 参数：`device_id`, `doctor_id`, `start_time`, `end_time`
  - 业务逻辑：检查设备时间冲突

- GET `/api/schedule`
  - 获取医生出诊时间表
