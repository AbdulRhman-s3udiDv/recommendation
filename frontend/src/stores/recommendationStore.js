import { create } from 'zustand'
import { getRecommendations, getAllRecommendations } from '../api/recommendations'

const METHODS = ['user-based', 'item-based', 'svd', 'ncf', 'tfidf', 'knowledge', 'hybrid']

const useRecommendationStore = create((set, get) => ({
  byMethod: {},
  loading: {},
  errors: {},
  explanation: '',
  explanationLoading: false,

  fetchMethod: async (method, k = 10) => {
    set(s => ({ loading: { ...s.loading, [method]: true }, errors: { ...s.errors, [method]: null } }))
    try {
      const { data } = await getRecommendations(method, k)
      set(s => ({
        byMethod: { ...s.byMethod, [method]: data },
        loading: { ...s.loading, [method]: false },
      }))
    } catch (err) {
      set(s => ({
        loading: { ...s.loading, [method]: false },
        errors: { ...s.errors, [method]: err.message },
      }))
    }
  },

  fetchAll: async (k = 10) => {
    const loadingAll = METHODS.reduce((a, m) => ({ ...a, [m]: true }), {})
    set({ loading: loadingAll })
    try {
      const { data } = await getAllRecommendations(k)
      // Backend uses underscore keys (user_based), frontend uses hyphen keys (user-based)
      const remapped = {}
      Object.entries(data).forEach(([key, val]) => {
        remapped[key.replace(/_/g, '-')] = val
      })
      set({ byMethod: remapped, loading: {} })
    } catch {
      set({ loading: {} })
    }
  },

  streamExplanation: async (method, productIds) => {
    set({ explanation: '', explanationLoading: true })
    const token = localStorage.getItem('access_token')
    try {
      const response = await fetch('/api/v1/recommendations/explain', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
        },
        body: JSON.stringify({ method, product_ids: productIds }),
      })
      if (!response.ok || !response.body) {
        set({ explanationLoading: false })
        return
      }
      const reader = response.body.getReader()
      const decoder = new TextDecoder()
      while (true) {
        const { done, value } = await reader.read()
        if (done) break
        const text = decoder.decode(value, { stream: true })
        for (const line of text.split('\n')) {
          if (line.startsWith('data: ')) {
            const data = line.slice(6)
            if (data === '[DONE]') { set({ explanationLoading: false }); return }
            if (data) set(s => ({ explanation: s.explanation + data }))
          }
        }
      }
    } catch {
      // silently fail
    }
    set({ explanationLoading: false })
  },

  clearExplanation: () => set({ explanation: '', explanationLoading: false }),
}))

export default useRecommendationStore
