import apiClient from './client'

export const checkout = () => apiClient.post('/orders')
export const getOrders = () => apiClient.get('/orders')
export const getOrder = (id) => apiClient.get(`/orders/${id}`)
