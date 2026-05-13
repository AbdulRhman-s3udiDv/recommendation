import { create } from 'zustand'
import { login as apiLogin, register as apiRegister } from '../api/auth'

const useAuthStore = create((set, get) => ({
  user: null,
  accessToken: null,
  refreshToken: null,
  isAuthenticated: false,
  isLoading: false,
  error: null,

  hydrate: () => {
    const token = localStorage.getItem('access_token')
    const refresh = localStorage.getItem('refresh_token')
    const user = JSON.parse(localStorage.getItem('user') || 'null')
    if (token && user) {
      set({ accessToken: token, refreshToken: refresh, user, isAuthenticated: true })
    }
  },

  login: async (email, password) => {
    set({ isLoading: true, error: null })
    try {
      const { data } = await apiLogin(email, password)
      localStorage.setItem('access_token', data.access_token)
      localStorage.setItem('refresh_token', data.refresh_token)
      localStorage.setItem('user', JSON.stringify(data.user))
      set({
        accessToken: data.access_token,
        refreshToken: data.refresh_token,
        user: data.user,
        isAuthenticated: true,
        isLoading: false,
      })
      return data.user
    } catch (err) {
      set({ isLoading: false, error: err.response?.data?.detail || 'Login failed' })
      throw err
    }
  },

  register: async (email, password, display_name) => {
    set({ isLoading: true, error: null })
    try {
      const { data } = await apiRegister(email, password, display_name)
      localStorage.setItem('access_token', data.access_token)
      localStorage.setItem('refresh_token', data.refresh_token)
      localStorage.setItem('user', JSON.stringify(data.user))
      set({
        accessToken: data.access_token,
        refreshToken: data.refresh_token,
        user: data.user,
        isAuthenticated: true,
        isLoading: false,
      })
      return data.user
    } catch (err) {
      set({ isLoading: false, error: err.response?.data?.detail || 'Registration failed' })
      throw err
    }
  },

  logout: () => {
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
    localStorage.removeItem('user')
    set({ user: null, accessToken: null, refreshToken: null, isAuthenticated: false })
  },

  setTokens: (access, refresh) => {
    localStorage.setItem('access_token', access)
    if (refresh) localStorage.setItem('refresh_token', refresh)
    set({ accessToken: access, ...(refresh ? { refreshToken: refresh } : {}) })
  },

  updateUser: (updates) => {
    const updated = { ...get().user, ...updates }
    localStorage.setItem('user', JSON.stringify(updated))
    set({ user: updated })
  },
}))

export default useAuthStore
