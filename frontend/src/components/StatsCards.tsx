import { useState, useEffect } from 'react';
import { FileText, CheckCircle2, XCircle, Loader2 } from 'lucide-react';
import { documentApi } from '../services/api';
import type { StatsResponse } from '../types/document';

export function StatsCards() {
  const [stats, setStats] = useState<StatsResponse | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const data = await documentApi.stats();
        setStats(data);
      } catch (error) {
        console.error('Failed to fetch stats:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
    const interval = setInterval(fetchStats, 10000);
    return () => clearInterval(interval);
  }, []);

  if (loading || !stats) {
    return (
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {[1, 2, 3, 4].map((i) => (
          <div key={i} className="bg-white rounded-2xl border border-slate-200 p-6 animate-pulse">
            <div className="h-10 bg-slate-200 rounded mb-2" />
            <div className="h-4 bg-slate-200 rounded w-20" />
          </div>
        ))}
      </div>
    );
  }

  const cards = [
    {
      label: 'Total Documents',
      value: stats.total,
      icon: FileText,
      color: 'bg-blue-500',
      bgColor: 'bg-blue-50',
    },
    {
      label: 'Processing',
      value: (stats.by_status.pending || 0) + (stats.by_status.queued || 0) + 
             (stats.by_status.processing || 0) + (stats.by_status.extracting || 0) + 
             (stats.by_status.tagging || 0),
      icon: Loader2,
      color: 'bg-yellow-500',
      bgColor: 'bg-yellow-50',
      animate: true,
    },
    {
      label: 'Completed',
      value: stats.by_status.completed || 0,
      icon: CheckCircle2,
      color: 'bg-green-500',
      bgColor: 'bg-green-50',
    },
    {
      label: 'Failed',
      value: stats.by_status.failed || 0,
      icon: XCircle,
      color: 'bg-red-500',
      bgColor: 'bg-red-50',
    },
  ];

  return (
    <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
      {cards.map((card) => (
        <div
          key={card.label}
          className="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm hover:shadow-md transition-shadow"
        >
          <div className="flex items-center justify-between mb-4">
            <div className={`w-12 h-12 ${card.bgColor} rounded-xl flex items-center justify-center`}>
              <card.icon className={`w-6 h-6 text-slate-600 ${card.animate ? 'animate-spin' : ''}`} />
            </div>
            <div className={`w-2 h-2 rounded-full ${card.color}`} />
          </div>
          <p className="text-3xl font-bold text-slate-900">{card.value}</p>
          <p className="text-sm text-slate-500 mt-1">{card.label}</p>
        </div>
      ))}
    </div>
  );
}
