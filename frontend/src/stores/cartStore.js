import { create } from 'zustand'
import { getCart, addToCart, updateCartItem, removeCartItem, clearCart as apiClearCart, getAlsoBought } from '../api/cart'
import { checkout as apiCheckout } from '../api/orders'

const useCartStore = create((set, get) => ({
  items: [],
  total: 0,
  itemCount: 0,
  alsoBought: [],
  isLoading: false,
  checkoutDone: false,

  fetchCart: async () => {
    set({ isLoading: true })
    try {
      const { data } = await getCart()
      set({ items: data.items, total: data.total, itemCount: data.item_count, isLoading: false })
      if (data.items.length > 0) {
        const ids = data.items.map(i => i.product_id)
        const { data: recs } = await getAlsoBought(ids)
        set({ alsoBought: recs.items || [] })
      }
    } catch {
      set({ isLoading: false })
    }
  },

  addItem: async (product_id, quantity = 1) => {
    await addToCart(product_id, quantity)
    await get().fetchCart()
  },

  updateItem: async (product_id, quantity) => {
    if (quantity <= 0) {
      await get().removeItem(product_id)
      return
    }
    await updateCartItem(product_id, quantity)
    await get().fetchCart()
  },

  removeItem: async (product_id) => {
    await removeCartItem(product_id)
    await get().fetchCart()
  },

  clearCart: async () => {
    await apiClearCart()
    set({ items: [], total: 0, itemCount: 0, alsoBought: [] })
  },

  checkout: async () => {
    const { data } = await apiCheckout()
    set({ items: [], total: 0, itemCount: 0, alsoBought: [], checkoutDone: true })
    return data
  },
}))

export default useCartStore
