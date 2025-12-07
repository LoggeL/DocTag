export type ProcessingStatus = 
  | 'pending'
  | 'queued'
  | 'processing'
  | 'extracting'
  | 'tagging'
  | 'completed'
  | 'failed';

export interface Document {
  id: number;
  original_filename: string;
  file_size: number;
  storage_path: string;
  content_type: string;
  status: ProcessingStatus;
  error_message: string | null;
  extracted_markdown: string | null;
  page_count: number | null;
  title: string | null;
  category: string | null;
  tags: string[] | null;
  summary: string | null;
  language: string | null;
  document_type: string | null;
  extracted_entities: Record<string, string[]> | null;
  key_topics: string[] | null;
  created_at: string;
  updated_at: string;
  processed_at: string | null;
  job_id: string | null;
}

export interface DocumentListResponse {
  documents: Document[];
  total: number;
  page: number;
  limit: number;
  pages: number;
}

export interface StatsResponse {
  total: number;
  by_status: Record<ProcessingStatus, number>;
}

export interface UploadResponse {
  id: number;
  filename: string;
  status: string;
  message: string;
}
