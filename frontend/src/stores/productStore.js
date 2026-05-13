import { create } from 'zustand'
import { getProducts, getSimilarityCoords } from '../api/products'

const useProductStore = create((set, get) => ({
  products: [],
  total: 0,
  page: 1,
  limit: 20,
  filters: {},
  selectedProduct: null,
  similarityCoords: [],
  isLoading: false,
  isLoadingCoords: false,

  fetchProducts: async (filters = {}, page = 1) => {
    set({ isLoading: true })
    try {
      const { data } = await getProducts({ ...filters, page, limit: get().limit })
      set({
        products: page === 1 ? data.items : [...get().products, ...data.items],
        total: data.total,
        page,
        filters,
        isLoading: false,
      })
    } catch {
      set({ isLoading: false })
    }
  },

  loadMore: async () => {
    const { page, filters } = get()
    await get().fetchProducts(filters, page + 1)
  },

  setFilters: (newFilters) => {
    const filters = { ...get().filters, ...newFilters }
    set({ filters })
    get().fetchProducts(filters, 1)
  },

  clearFilters: () => {
    set({ filters: {} })
    get().fetchProducts({}, 1)
  },

  fetchSimilarityCoords: async () => {
    if (get().similarityCoords.length > 0) return
    set({ isLoadingCoords: true })
    try {
      const { data } = await getSimilarityCoords()
      set({ similarityCoords: data, isLoadingCoords: false })
    } catch {
      set({ isLoadingCoords: false })
    }
  },

  setSelectedProduct: (product) => set({ selectedProduct: product }),
}))

export default useProductStore
