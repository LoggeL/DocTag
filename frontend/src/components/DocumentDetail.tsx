import { X, FileText, Calendar, Tag, Hash, Globe, BookOpen, Users, Building, MapPin, DollarSign } from 'lucide-react';
import { StatusBadge } from './StatusBadge';
import type { Document } from '../types/document';

interface DocumentDetailProps {
  document: Document;
  onClose: () => void;
}

export function DocumentDetail({ document, onClose }: DocumentDetailProps) {
  const formatDate = (dateString: string | null): string => {
    if (!dateString) return '—';
    return new Date(dateString).toLocaleString();
  };

  const formatFileSize = (bytes: number): string => {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
  };

  return (
    <div className="fixed inset-0 z-50 overflow-y-auto">
      {/* Backdrop */}
      <div
        className="fixed inset-0 bg-black/50 backdrop-blur-sm"
        onClick={onClose}
      />
      
      {/* Modal */}
      <div className="relative min-h-screen flex items-center justify-center p-4">
        <div className="relative bg-white rounded-2xl shadow-2xl max-w-3xl w-full max-h-[90vh] overflow-hidden">
          {/* Header */}
          <div className="flex items-start justify-between p-6 border-b border-slate-200">
            <div className="flex items-center gap-4">
              <div className="w-12 h-12 bg-red-50 rounded-xl flex items-center justify-center">
                <FileText className="w-6 h-6 text-red-500" />
              </div>
              <div>
                <h2 className="text-xl font-semibold text-slate-900">
                  {document.title || document.original_filename}
                </h2>
                {document.title && (
                  <p className="text-sm text-slate-500">{document.original_filename}</p>
                )}
              </div>
            </div>
            <button
              onClick={onClose}
              className="p-2 text-slate-400 hover:text-slate-600 hover:bg-slate-100 rounded-lg transition-colors"
            >
              <X className="w-5 h-5" />
            </button>
          </div>

          {/* Content */}
          <div className="p-6 overflow-y-auto max-h-[calc(90vh-200px)] space-y-6">
            {/* Status and Basic Info */}
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              <div className="bg-slate-50 rounded-xl p-4">
                <p className="text-xs text-slate-500 mb-1">Status</p>
                <StatusBadge status={document.status} />
              </div>
              <div className="bg-slate-50 rounded-xl p-4">
                <p className="text-xs text-slate-500 mb-1">File Size</p>
                <p className="text-sm font-medium text-slate-700">{formatFileSize(document.file_size)}</p>
              </div>
              <div className="bg-slate-50 rounded-xl p-4">
                <p className="text-xs text-slate-500 mb-1">Pages</p>
                <p className="text-sm font-medium text-slate-700">{document.page_count ?? '—'}</p>
              </div>
              <div className="bg-slate-50 rounded-xl p-4">
                <p className="text-xs text-slate-500 mb-1">Language</p>
                <p className="text-sm font-medium text-slate-700">{document.language || '—'}</p>
              </div>
            </div>

            {/* Error Message */}
            {document.error_message && (
              <div className="bg-red-50 border border-red-200 rounded-xl p-4">
                <p className="text-sm font-medium text-red-700">Error</p>
                <p className="text-sm text-red-600 mt-1">{document.error_message}</p>
              </div>
            )}

            {/* Category and Type */}
            {(document.category || document.document_type) && (
              <div className="flex flex-wrap gap-3">
                {document.category && (
                  <div className="flex items-center gap-2 px-3 py-2 bg-blue-50 text-blue-700 rounded-lg">
                    <Hash className="w-4 h-4" />
                    <span className="text-sm font-medium">{document.category}</span>
                  </div>
                )}
                {document.document_type && (
                  <div className="flex items-center gap-2 px-3 py-2 bg-purple-50 text-purple-700 rounded-lg">
                    <BookOpen className="w-4 h-4" />
                    <span className="text-sm font-medium">{document.document_type}</span>
                  </div>
                )}
              </div>
            )}

            {/* Tags */}
            {document.tags && document.tags.length > 0 && (
              <div>
                <div className="flex items-center gap-2 mb-3">
                  <Tag className="w-4 h-4 text-slate-500" />
                  <h3 className="text-sm font-medium text-slate-700">Tags</h3>
                </div>
                <div className="flex flex-wrap gap-2">
                  {document.tags.map((tag, index) => (
                    <span
                      key={index}
                      className="px-3 py-1 bg-slate-100 text-slate-700 rounded-full text-sm"
                    >
                      {tag}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* Key Topics */}
            {document.key_topics && document.key_topics.length > 0 && (
              <div>
                <div className="flex items-center gap-2 mb-3">
                  <Globe className="w-4 h-4 text-slate-500" />
                  <h3 className="text-sm font-medium text-slate-700">Key Topics</h3>
                </div>
                <div className="flex flex-wrap gap-2">
                  {document.key_topics.map((topic, index) => (
                    <span
                      key={index}
                      className="px-3 py-1 bg-green-50 text-green-700 rounded-full text-sm"
                    >
                      {topic}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* Summary */}
            {document.summary && (
              <div>
                <h3 className="text-sm font-medium text-slate-700 mb-2">Summary</h3>
                <p className="text-sm text-slate-600 bg-slate-50 rounded-xl p-4">
                  {document.summary}
                </p>
              </div>
            )}

            {/* Extracted Entities */}
            {document.extracted_entities && Object.keys(document.extracted_entities).length > 0 && (
              <div>
                <h3 className="text-sm font-medium text-slate-700 mb-3">Extracted Entities</h3>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  {document.extracted_entities.people && document.extracted_entities.people.length > 0 && (
                    <div className="bg-slate-50 rounded-xl p-4">
                      <div className="flex items-center gap-2 mb-2">
                        <Users className="w-4 h-4 text-slate-500" />
                        <span className="text-xs font-medium text-slate-500">People</span>
                      </div>
                      <div className="flex flex-wrap gap-1">
                        {document.extracted_entities.people.map((person, i) => (
                          <span key={i} className="text-sm text-slate-700">{person}{i < document.extracted_entities!.people.length - 1 ? ',' : ''}</span>
                        ))}
                      </div>
                    </div>
                  )}
                  {document.extracted_entities.organizations && document.extracted_entities.organizations.length > 0 && (
                    <div className="bg-slate-50 rounded-xl p-4">
                      <div className="flex items-center gap-2 mb-2">
                        <Building className="w-4 h-4 text-slate-500" />
                        <span className="text-xs font-medium text-slate-500">Organizations</span>
                      </div>
                      <div className="flex flex-wrap gap-1">
                        {document.extracted_entities.organizations.map((org, i) => (
                          <span key={i} className="text-sm text-slate-700">{org}{i < document.extracted_entities!.organizations.length - 1 ? ',' : ''}</span>
                        ))}
                      </div>
                    </div>
                  )}
                  {document.extracted_entities.locations && document.extracted_entities.locations.length > 0 && (
                    <div className="bg-slate-50 rounded-xl p-4">
                      <div className="flex items-center gap-2 mb-2">
                        <MapPin className="w-4 h-4 text-slate-500" />
                        <span className="text-xs font-medium text-slate-500">Locations</span>
                      </div>
                      <div className="flex flex-wrap gap-1">
                        {document.extracted_entities.locations.map((loc, i) => (
                          <span key={i} className="text-sm text-slate-700">{loc}{i < document.extracted_entities!.locations.length - 1 ? ',' : ''}</span>
                        ))}
                      </div>
                    </div>
                  )}
                  {document.extracted_entities.amounts && document.extracted_entities.amounts.length > 0 && (
                    <div className="bg-slate-50 rounded-xl p-4">
                      <div className="flex items-center gap-2 mb-2">
                        <DollarSign className="w-4 h-4 text-slate-500" />
                        <span className="text-xs font-medium text-slate-500">Amounts</span>
                      </div>
                      <div className="flex flex-wrap gap-1">
                        {document.extracted_entities.amounts.map((amount, i) => (
                          <span key={i} className="text-sm text-slate-700">{amount}{i < document.extracted_entities!.amounts.length - 1 ? ',' : ''}</span>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              </div>
            )}

            {/* Timestamps */}
            <div className="border-t border-slate-200 pt-4">
              <div className="flex items-center gap-2 mb-3">
                <Calendar className="w-4 h-4 text-slate-500" />
                <h3 className="text-sm font-medium text-slate-700">Timeline</h3>
              </div>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
                <div>
                  <p className="text-slate-500">Uploaded</p>
                  <p className="text-slate-700">{formatDate(document.created_at)}</p>
                </div>
                <div>
                  <p className="text-slate-500">Last Updated</p>
                  <p className="text-slate-700">{formatDate(document.updated_at)}</p>
                </div>
                <div>
                  <p className="text-slate-500">Processed</p>
                  <p className="text-slate-700">{formatDate(document.processed_at)}</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
