import { FileUpload } from '../components/FileUpload';
import { FileText, Zap, Tag, Shield } from 'lucide-react';

export function UploadPage() {
  const features = [
    {
      icon: FileText,
      title: 'PDF Processing',
      description: 'Advanced document parsing with layout extraction',
    },
    {
      icon: Zap,
      title: 'Fast Processing',
      description: 'Async queue-based processing for scalability',
    },
    {
      icon: Tag,
      title: 'AI Tagging',
      description: 'Automatic categorization and metadata extraction',
    },
    {
      icon: Shield,
      title: 'Secure Storage',
      description: 'Documents are safely stored and never lost',
    },
  ];

  return (
    <div className="max-w-4xl mx-auto">
      {/* Hero Section */}
      <div className="text-center mb-12">
        <h1 className="text-4xl font-bold text-slate-900 mb-4">
          Upload Your Documents
        </h1>
        <p className="text-lg text-slate-600 max-w-2xl mx-auto">
          Simply drag and drop your PDF files. Our AI will automatically extract content, 
          analyze the document, and generate relevant tags and metadata.
        </p>
      </div>

      {/* Upload Component */}
      <FileUpload />

      {/* Features Grid */}
      <div className="mt-16 grid grid-cols-2 md:grid-cols-4 gap-6">
        {features.map((feature) => (
          <div
            key={feature.title}
            className="text-center p-6 bg-white rounded-2xl border border-slate-200 shadow-sm"
          >
            <div className="w-12 h-12 bg-blue-50 rounded-xl flex items-center justify-center mx-auto mb-4">
              <feature.icon className="w-6 h-6 text-blue-600" />
            </div>
            <h3 className="text-sm font-semibold text-slate-900 mb-1">
              {feature.title}
            </h3>
            <p className="text-xs text-slate-500">{feature.description}</p>
          </div>
        ))}
      </div>

      {/* Instructions */}
      <div className="mt-12 bg-gradient-to-br from-blue-50 to-indigo-50 rounded-2xl p-8 border border-blue-100">
        <h2 className="text-lg font-semibold text-slate-900 mb-4">
          How it works
        </h2>
        <ol className="space-y-3">
          <li className="flex items-start gap-3">
            <span className="flex-shrink-0 w-6 h-6 bg-blue-600 text-white rounded-full flex items-center justify-center text-sm font-medium">
              1
            </span>
            <span className="text-slate-700">
              Upload your PDF document by dragging it into the upload zone or clicking to browse
            </span>
          </li>
          <li className="flex items-start gap-3">
            <span className="flex-shrink-0 w-6 h-6 bg-blue-600 text-white rounded-full flex items-center justify-center text-sm font-medium">
              2
            </span>
            <span className="text-slate-700">
              The document is queued for processing and stored securely
            </span>
          </li>
          <li className="flex items-start gap-3">
            <span className="flex-shrink-0 w-6 h-6 bg-blue-600 text-white rounded-full flex items-center justify-center text-sm font-medium">
              3
            </span>
            <span className="text-slate-700">
              Our AI extracts the content and generates tags, categories, and summaries
            </span>
          </li>
          <li className="flex items-start gap-3">
            <span className="flex-shrink-0 w-6 h-6 bg-blue-600 text-white rounded-full flex items-center justify-center text-sm font-medium">
              4
            </span>
            <span className="text-slate-700">
              View the results in the Admin Dashboard
            </span>
          </li>
        </ol>
      </div>
    </div>
  );
}
