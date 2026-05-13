import apiClient from './client'

export const submitRating = (product_id, rating) =>
  apiClient.post('/ratings', { product_id, rating })

export const getUserRatings = () =>
  apiClient.get('/ratings')
