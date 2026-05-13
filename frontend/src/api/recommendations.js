import apiClient from './client'

export const getRecommendations = (method, k = 10) =>
  apiClient.get(`/recommendations/${method}`, { params: { k } })

export const getAllRecommendations = (k = 10) =>
  apiClient.get('/recommendations/all', { params: { k } })

export const getExplainUrl = (method, productIds) =>
  `/api/v1/recommendations/explain?method=${method}&product_ids=${productIds.join(',')}`
