import { 
  Clock, 
  Loader2, 
  CheckCircle2, 
  XCircle, 
  FileSearch,
  Tags,
  ListOrdered
} from 'lucide-react';
import type { ProcessingStatus } from '../types/document';

interface StatusBadgeProps {
  status: ProcessingStatus;
  className?: string;
}

const statusConfig: Record<ProcessingStatus, {
  label: string;
  icon: typeof Clock;
  colors: string;
}> = {
  pending: {
    label: 'Pending',
    icon: Clock,
    colors: 'bg-slate-100 text-slate-700 border-slate-200',
  },
  queued: {
    label: 'Queued',
    icon: ListOrdered,
    colors: 'bg-yellow-50 text-yellow-700 border-yellow-200',
  },
  processing: {
    label: 'Processing',
    icon: Loader2,
    colors: 'bg-blue-50 text-blue-700 border-blue-200',
  },
  extracting: {
    label: 'Extracting',
    icon: FileSearch,
    colors: 'bg-purple-50 text-purple-700 border-purple-200',
  },
  tagging: {
    label: 'Tagging',
    icon: Tags,
    colors: 'bg-indigo-50 text-indigo-700 border-indigo-200',
  },
  completed: {
    label: 'Completed',
    icon: CheckCircle2,
    colors: 'bg-green-50 text-green-700 border-green-200',
  },
  failed: {
    label: 'Failed',
    icon: XCircle,
    colors: 'bg-red-50 text-red-700 border-red-200',
  },
};

export function StatusBadge({ status, className = '' }: StatusBadgeProps) {
  const config = statusConfig[status] || statusConfig.pending;
  const Icon = config.icon;
  const isAnimated = ['processing', 'extracting', 'tagging'].includes(status);

  return (
    <span
      className={`
        inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-medium border
        ${config.colors}
        ${className}
      `}
    >
      <Icon className={`w-3.5 h-3.5 ${isAnimated ? 'animate-spin' : ''}`} />
      {config.label}
    </span>
  );
}
