import apiClient from './client'

export const getProducts = (params) =>
  apiClient.get('/products', { params })

export const getProduct = (id) =>
  apiClient.get(`/products/${id}`)

export const searchProducts = (q) =>
  apiClient.get('/products/search', { params: { q } })

export const getSimilarityCoords = () =>
  apiClient.get('/products/similarity-coords')
