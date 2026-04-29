import request from '../utils/request';

export function login(username, password) {
  return request.post('/login', { username, password });
}

export function getMe() {
  return request.get('/me');
}

export function getUsers(params) {
  return request.get('/users', { params });
}

export function createUser(data) {
  return request.post('/users', data);
}

export function updateUser(userId, data) {
  return request.put(`/users/${userId}`, data);
}

export function deleteUser(userId) {
  return request.delete(`/users/${userId}`);
}

export function resetPassword(userId, newPassword) {
  return request.post(`/users/${userId}/reset-password`, { new_password: newPassword });
}
