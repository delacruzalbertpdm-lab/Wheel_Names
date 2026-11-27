import { apiRequest } from './client';

export function fetchCompanies(params = {}) {
  const query = new URLSearchParams();
  if (params.search) query.set('search', params.search);
  const qs = query.toString();
  return apiRequest(`/companies/${qs ? `?${qs}` : ''}`);
}

export function createCompany(payload) {
  return apiRequest('/companies/', {
    method: 'POST',
    body: JSON.stringify(payload),
  });
}

export function updateCompany(id, payload) {
  return apiRequest(`/companies/${id}/`, {
    method: 'PATCH',
    body: JSON.stringify(payload),
  });
}

export function deleteCompany(id) {
  return apiRequest(`/companies/${id}/`, {
    method: 'DELETE',
  });
}
