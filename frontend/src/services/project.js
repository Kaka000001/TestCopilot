import request from '../utils/request';

export function getProjects(params) {
  return request.get('/projects', { params });
}

export function createProject(data) {
  return request.post('/projects', data);
}

export function getProject(id) {
  return request.get(`/projects/${id}`);
}

export function updateProject(id, data) {
  return request.put(`/projects/${id}`, data);
}

export function deleteProject(id) {
  return request.delete(`/projects/${id}`);
}

export function getEnvironments(projectId, params) {
  return request.get(`/projects/${projectId}/environments`, { params });
}

export function createEnvironment(data) {
  return request.post('/environments', data);
}

export function updateEnvironment(id, data) {
  return request.put(`/environments/${id}`, data);
}

export function deleteEnvironment(id) {
  return request.delete(`/environments/${id}`);
}
