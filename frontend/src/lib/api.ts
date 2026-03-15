import axios, { AxiosInstance, AxiosError } from 'axios';
import type {
  AuthTokens, User, Project, ProjectSettings, ProjectListResponse,
  GenerationResponse, Script, Scene, Render, Asset
} from '@/types';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

class ApiClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: `${API_URL}/api/v1`,
      headers: { 'Content-Type': 'application/json' },
      timeout: 30000,
    });

    // Attach token to every request
    this.client.interceptors.request.use((config) => {
      const token = typeof window !== 'undefined' ? localStorage.getItem('access_token') : null;
      if (token) config.headers.Authorization = `Bearer ${token}`;
      return config;
    });

    // Handle 401 by redirecting to login
    this.client.interceptors.response.use(
      (r) => r,
      (err: AxiosError) => {
        if (err.response?.status === 401 && typeof window !== 'undefined') {
          localStorage.removeItem('access_token');
          localStorage.removeItem('refresh_token');
          window.location.href = '/auth/login';
        }
        return Promise.reject(err);
      }
    );
  }

  // Auth
  async register(email: string, username: string, password: string, full_name?: string): Promise<AuthTokens> {
    const { data } = await this.client.post('/auth/register', { email, username, password, full_name });
    return data;
  }

  async login(email: string, password: string): Promise<AuthTokens> {
    const { data } = await this.client.post('/auth/login', { email, password });
    return data;
  }

  async getMe(): Promise<User> {
    const { data } = await this.client.get('/auth/me');
    return data;
  }

  async updateMe(full_name: string): Promise<User> {
    const { data } = await this.client.put('/auth/me', null, { params: { full_name } });
    return data;
  }

  // Projects
  async listProjects(page = 1, per_page = 10): Promise<ProjectListResponse> {
    const { data } = await this.client.get('/projects', { params: { page, per_page } });
    return data;
  }

  async getProject(id: string): Promise<Project> {
    const { data } = await this.client.get(`/projects/${id}`);
    return data;
  }

  async createProject(title: string, topic: string, settings?: Partial<ProjectSettings>): Promise<Project> {
    const { data } = await this.client.post('/projects', { title, topic, settings });
    return data;
  }

  async updateProject(id: string, updates: Partial<Project & { settings: Partial<ProjectSettings> }>): Promise<Project> {
    const { data } = await this.client.put(`/projects/${id}`, updates);
    return data;
  }

  async deleteProject(id: string): Promise<void> {
    await this.client.delete(`/projects/${id}`);
  }

  // Generation
  async generateContent(projectId: string): Promise<GenerationResponse> {
    const { data } = await this.client.post(`/generate/${projectId}`);
    return data;
  }

  async getScript(projectId: string): Promise<Script> {
    const { data } = await this.client.get(`/generate/${projectId}/script`);
    return data;
  }

  async updateScript(projectId: string, updates: Partial<Script>): Promise<Script> {
    const { data } = await this.client.put(`/generate/${projectId}/script`, updates);
    return data;
  }

  async getScenes(projectId: string): Promise<Scene[]> {
    const { data } = await this.client.get(`/generate/${projectId}/scenes`);
    return data;
  }

  // Render
  async startRender(projectId: string): Promise<Render> {
    const { data } = await this.client.post(`/render/${projectId}`);
    return data;
  }

  async getRenderStatus(projectId: string): Promise<Render> {
    const { data } = await this.client.get(`/render/${projectId}/status`);
    return data;
  }

  async getRenderHistory(projectId: string): Promise<Render[]> {
    const { data } = await this.client.get(`/render/${projectId}/history`);
    return data;
  }

  // Assets
  async getProjectAssets(projectId: string): Promise<Asset[]> {
    const { data } = await this.client.get(`/assets/project/${projectId}`);
    return data;
  }

  getAssetDownloadUrl(assetId: string): string {
    return `${API_URL}/api/v1/assets/${assetId}/download`;
  }

  getFileUrl(path: string): string {
    if (!path) return '';
    if (path.startsWith('http')) return path;
    return `${API_URL}${path}`;
  }

  // Health
  async health(): Promise<{ status: string; providers: Record<string, string> }> {
    const { data } = await this.client.get('/health');
    return data;
  }
}

export const api = new ApiClient();
