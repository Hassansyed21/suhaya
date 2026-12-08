/// Token provider is supplied by the selected identity SDK at runtime.
/// This module never stores access tokens in localStorage or sessionStorage.
export type AccessTokenProvider = () => Promise<string | null>

let tokenProvider: AccessTokenProvider | null = null
const apiBase = (import.meta.env.VITE_API_BASE_URL as string | undefined)?.replace(/\/$/, '')

export function configureSuhayaApi(provider: AccessTokenProvider) {
  tokenProvider = provider
}

export class SuhayaApiError extends Error {
  constructor(message: string, public readonly status: number) {
    super(message)
    this.name = 'SuhayaApiError'
  }
}

async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
  if (!apiBase) throw new SuhayaApiError('Suhaya API URL is not configured.', 0)
  if (!tokenProvider) throw new SuhayaApiError('Sign-in provider is not connected.', 0)
  const token = await tokenProvider()
  if (!token) throw new SuhayaApiError('A valid sign-in session is required.', 401)
  const response = await fetch(`${apiBase}${path}`, {
    ...init,
    headers: {
      Accept: 'application/json',
      Authorization: `Bearer ${token}`,
      ...(init.body ? { 'Content-Type': 'application/json' } : {}),
      ...init.headers,
    },
    credentials: 'omit',
  })
  if (response.status === 204) return undefined as T
  const payload = await response.json().catch(() => ({}))
  if (!response.ok) {
    const message = typeof payload.detail === 'string' ? payload.detail : 'The request could not be completed.'
    throw new SuhayaApiError(message, response.status)
  }
  return payload as T
}

export interface PatientProfile {
  display_name: string | null
  preferred_language: string
  consent_version: string | null
  consent_accepted_at: string | null
}

export interface Pregnancy {
  id: string
  lmp_date: string | null
  due_date: string
  date_basis: 'lmp_estimate' | 'clinician_confirmed_edd'
  status: 'active' | 'completed' | 'ended'
}

export interface PregnancyProgress {
  gestational_weeks: number
  gestational_days: number
  estimated_due_date: string
  date_basis: string
  disclaimer: string
}

export interface PatientReminder {
  id: string
  title: string
  category: 'appointment' | 'personal' | 'wellbeing' | 'medication'
  remind_at: string
  is_completed: boolean
}

export interface NewbornProfile {
  id: string
  display_name: string | null
  date_of_birth: string
}

export interface MedicalRecord {
  id: string
  record_type: string
  file_name: string
  content_type: string
  size_bytes: number
  status: 'pending_upload' | 'pending_scan' | 'available' | 'rejected'
}

export const patientApi = {
  getProfile: () => request<PatientProfile>('/v1/profile/me'),
  updateProfile: (data: { display_name: string | null; preferred_language: string; consent_version?: string; consent_accepted?: boolean }) =>
    request<PatientProfile>('/v1/profile/me', { method: 'PUT', body: JSON.stringify(data) }),
  getPregnancy: () => request<Pregnancy>('/v1/pregnancies/current'),
  getPregnancyProgress: () => request<PregnancyProgress>('/v1/pregnancies/current/progress'),
  createPregnancy: (data: { lmp_date?: string; clinician_confirmed_edd?: string }) =>
    request<Pregnancy>('/v1/pregnancies', { method: 'POST', body: JSON.stringify(data) }),
  getReminders: () => request<PatientReminder[]>('/v1/reminders'),
  createReminder: (data: { title: string; category: PatientReminder['category']; remind_at: string }) =>
    request<PatientReminder>('/v1/reminders', { method: 'POST', body: JSON.stringify(data) }),
  completeReminder: (id: string, is_completed: boolean) =>
    request<PatientReminder>(`/v1/reminders/${encodeURIComponent(id)}`, { method: 'PATCH', body: JSON.stringify({ is_completed }) }),
  deleteReminder: (id: string) => request<void>(`/v1/reminders/${encodeURIComponent(id)}`, { method: 'DELETE' }),
  getNewborns: () => request<NewbornProfile[]>('/v1/newborns'),
  getRecords: () => request<MedicalRecord[]>('/v1/records'),
}
