import { StatsCards } from '../components/StatsCards';
import { DocumentList } from '../components/DocumentList';

export function AdminPage() {
  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-slate-900">Admin Dashboard</h1>
        <p className="text-slate-600 mt-2">
          Monitor document processing status and view extracted metadata
        </p>
      </div>

      {/* Stats Cards */}
      <StatsCards />

      {/* Document List */}
      <div>
        <h2 className="text-xl font-semibold text-slate-900 mb-4">All Documents</h2>
        <DocumentList />
      </div>
    </div>
  );
}
