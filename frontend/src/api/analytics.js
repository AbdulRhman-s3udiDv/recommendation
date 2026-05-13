import apiClient from './client'

export const getMetrics = () => apiClient.get('/analytics/metrics')
export const getComparison = () => apiClient.get('/analytics/comparison')
export const getUserActivity = () => apiClient.get('/analytics/user-activity')
