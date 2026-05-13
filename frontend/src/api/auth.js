import apiClient from './client'

export const login = (email, password) =>
  apiClient.post('/auth/login', { email, password })

export const register = (email, password, display_name) =>
  apiClient.post('/auth/register', { email, password, display_name })

export const refreshToken = (refresh_token) =>
  apiClient.post('/auth/refresh', { refresh_token })
