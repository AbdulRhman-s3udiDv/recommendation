import apiClient from './client'

export const submitPreferences = (data) =>
  apiClient.post('/onboarding/preferences', data)

export const getOnboardingRecs = () =>
  apiClient.get('/onboarding/recommendations')
