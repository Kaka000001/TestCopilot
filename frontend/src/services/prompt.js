import request from '../utils/request';

export function getPrompts(params) {
  return request.get('/prompts', { params });
}

export function getPrompt(id) {
  return request.get(`/prompts/${id}`);
}

export function createPrompt(data) {
  return request.post('/prompts', data);
}

export function updatePrompt(id, data) {
  return request.put(`/prompts/${id}`, data);
}

export function deletePrompt(id) {
  return request.delete(`/prompts/${id}`);
}
