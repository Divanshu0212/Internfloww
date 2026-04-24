import axios from 'axios';

const API_BASE = '/api';

const api = axios.create({
  baseURL: API_BASE,
  headers: { 'Content-Type': 'application/json' },
});

// Attach JWT token to every request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Auto-refresh on 401
api.interceptors.response.use(
  (res) => res,
  async (error) => {
    const originalRequest = error.config;
    if (error.response?.status === 401 && originalRequest && !originalRequest._retry) {
      originalRequest._retry = true;
      const refresh = localStorage.getItem('refresh_token');
      if (refresh) {
        try {
          const res = await axios.post(`${API_BASE}/auth/refresh/`, { refresh });
          localStorage.setItem('access_token', res.data.access);
          if (res.data.refresh) {
            localStorage.setItem('refresh_token', res.data.refresh);
          }
          originalRequest.headers.Authorization = `Bearer ${res.data.access}`;
          return api(originalRequest);
        } catch {
          localStorage.removeItem('access_token');
          localStorage.removeItem('refresh_token');
          window.location.href = '/login';
        }
      } else {
        localStorage.removeItem('access_token');
        window.location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

// Auth
export const authAPI = {
  register: (data: any) => api.post('/auth/register/', data),
  login: (data: any) => api.post('/auth/login/', data),
  me: () => api.get('/auth/me/'),
  updateMe: (data: any) => api.patch('/auth/me/', data),
};

// Profiles
export const profileAPI = {
  getMe: () => api.get('/profiles/me/'),
  update: (data: any) => api.patch('/profiles/me/', data),
  getById: (id: number) => api.get(`/profiles/${id}/`),
  getSkills: () => api.get('/profiles/me/skills/'),
  updateSkills: (skills: any[]) => api.put('/profiles/me/skills/', { skills }),
  getExperiences: () => api.get('/profiles/me/experiences/'),
  addExperience: (data: any) => api.post('/profiles/me/experiences/', data),
  updateExperience: (id: number, data: any) => api.patch(`/profiles/me/experiences/${id}/`, data),
  deleteExperience: (id: number) => api.delete(`/profiles/me/experiences/${id}/`),
  getProjects: () => api.get('/profiles/me/projects/'),
  addProject: (data: any) => api.post('/profiles/me/projects/', data),
  updateProject: (id: number, data: any) => api.patch(`/profiles/me/projects/${id}/`, data),
  deleteProject: (id: number) => api.delete(`/profiles/me/projects/${id}/`),
  uploadResume: (file: File) => {
    const fd = new FormData();
    fd.append('resume', file);
    return api.post('/profiles/me/resume/upload/', fd, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },
};

// Jobs
export const jobAPI = {
  list: (params?: any) => api.get('/jobs/', { params }),
  getById: (id: number) => api.get(`/jobs/${id}/`),
  create: (data: any) => api.post('/jobs/', data),
  update: (id: number, data: any) => api.patch(`/jobs/${id}/manage/`, data),
  delete: (id: number) => api.delete(`/jobs/${id}/manage/`),
  getMyJobs: () => api.get('/jobs/my/'),
  search: (q: string) => api.get('/jobs/search/', { params: { q } }),
  getRecommended: () => api.get('/jobs/recommended/'),
  getCompanies: () => api.get('/jobs/companies/'),
  getCompany: (slug: string) => api.get(`/jobs/companies/${slug}/`),
};

// Applications
export const applicationAPI = {
  list: (stage?: string) => api.get('/applications/', { params: stage ? { stage } : {} }),
  create: (data: any) => api.post('/applications/', data),
  update: (id: number, data: any) => api.patch(`/applications/${id}/`, data),
  delete: (id: number) => api.delete(`/applications/${id}/`),
  updateStage: (id: number, stage: string, notes?: string) =>
    api.patch(`/applications/${id}/stage/`, { stage, notes }),
  getStats: () => api.get('/applications/stats/'),
  getCalendarEvents: () => api.get('/applications/calendar/events/'),
};

// Community
export const communityAPI = {
  getForums: () => api.get('/forums/'),
  getForum: (slug: string) => api.get(`/forums/${slug}/`),
  getThreads: (slug: string) => api.get(`/forums/${slug}/threads/`),
  createThread: (slug: string, data: any) => api.post(`/forums/${slug}/threads/`, data),
  getReviews: (company?: string) =>
    api.get('/reviews/interview/', { params: company ? { company } : {} }),
  submitReview: (data: any) => api.post('/reviews/interview/', data),
  getOffers: (company?: string) =>
    api.get('/reviews/offers/', { params: company ? { company } : {} }),
  getAnalytics: (slug: string) => api.get(`/reviews/analytics/${slug}/`),
  getConnections: () => api.get('/network/connections/'),
  getNetworkViz: () => api.get('/network/visualisation/'),
};

// Hackathons
export const hackathonAPI = {
  list: (params?: any) => api.get('/hackathons/', { params }),
  getBySlug: (slug: string) => api.get(`/hackathons/${slug}/`),
  create: (data: any) => api.post('/hackathons/', data),
  getMyHackathons: () => api.get('/hackathons/my/'),
  register: (id: number, data?: any) => api.post(`/hackathons/registrations/${id}/register/`, data),
  getTeams: (params?: any) => api.get('/hackathons/teams/', { params }),
  createTeam: (data: any) => api.post('/hackathons/teams/', data),
  joinTeam: (id: number) => api.post(`/hackathons/teams/${id}/join/`),
  getSubmissions: (id: number) => api.get(`/hackathons/hosting/${id}/submissions/`),
  submitProject: (id: number, data: any) => api.post(`/hackathons/hosting/${id}/submissions/`, data),
  getLeaderboard: (id: number) => api.get(`/hackathons/hosting/${id}/leaderboard/`),
};

// ML
export const mlAPI = {
  getMatchScore: (data: any) => api.post('/ml/match/score', data),
  getRecommendations: (data: any) => api.post('/ml/recommend/', data),
  getSkillGap: (data: any) => api.post('/ml/skill-gap', data),
};

export default api;
