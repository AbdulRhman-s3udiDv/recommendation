import apiClient from './client'

export const getCart = () => apiClient.get('/cart')
export const addToCart = (product_id, quantity = 1) => apiClient.post('/cart/items', { product_id, quantity })
export const updateCartItem = (product_id, quantity) => apiClient.patch(`/cart/items/${product_id}`, { quantity })
export const removeCartItem = (product_id) => apiClient.delete(`/cart/items/${product_id}`)
export const clearCart = () => apiClient.delete('/cart')
export const getAlsoBought = (product_ids) => apiClient.get('/cart/also-bought', { params: { product_ids: product_ids.join(',') } })
