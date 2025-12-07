import axios from 'axios';
import type { Document, DocumentListResponse, StatsResponse, UploadResponse } from '../types/document';

const api = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

export const documentApi = {
  // Upload a new document
  upload: async (file: File): Promise<UploadResponse> => {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await api.post<UploadResponse>('/documents/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },

  // List documents with pagination and filters
  list: async (params?: {
    page?: number;
    limit?: number;
    status?: string;
    search?: string;
  }): Promise<DocumentListResponse> => {
    const response = await api.get<DocumentListResponse>('/documents/', { params });
    return response.data;
  },

  // Get a single document by ID
  get: async (id: number): Promise<Document> => {
    const response = await api.get<Document>(`/documents/${id}`);
    return response.data;
  },

  // Get statistics
  stats: async (): Promise<StatsResponse> => {
    const response = await api.get<StatsResponse>('/documents/stats');
    return response.data;
  },

  // Reprocess a failed document
  reprocess: async (id: number): Promise<{ message: string; job_id: string }> => {
    const response = await api.post(`/documents/${id}/reprocess`);
    return response.data;
  },
};
