import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { hackathonAPI } from '../api';

export default function HackathonsPage() {
  const [filter, setFilter] = useState('all');
  const [ordering, setOrdering] = useState('-created_at');
  const [hackathons, setHackathons] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [loadingMore, setLoadingMore] = useState(false);
  const [nextPage, setNextPage] = useState<string | null>(null);

  useEffect(() => {
    fetchHackathons(true);
  }, [ordering]);

  const fetchHackathons = async (reset = false) => {
    try {
      if (reset) setLoading(true);
      else setLoadingMore(true);

      // Extract page number if loading more
      let pageStr = '1';
      if (!reset && nextPage) {
        const params = new URLSearchParams(nextPage.split('?')[1]);
        pageStr = params.get('page') || '1';
      }

      // @ts-ignore - appending to existing params if any
      const response = await hackathonAPI.list({ ordering, page: pageStr });
      
      const results = response.data.results || response.data;
      setHackathons(prev => reset ? results : [...prev, ...results]);
      setNextPage(response.data.next || null);
    } catch (error) {
      console.error("Failed to load hackathons", error);
    } finally {
      if (reset) setLoading(false);
      else setLoadingMore(false);
    }
  };

  const filtered = filter === 'all'
    ? hackathons
    : filter === 'featured'
      ? hackathons.filter(h => h.is_featured)
      : hackathons.filter(h => h.format === filter);

  const fmtBadge: Record<string, { l: string, c: string }> = {
    virtual: { l: '🌐 Virtual', c: 'badge-info' },
    in_person: { l: '📍 In-Person', c: 'badge-success' },
    hybrid: { l: '🔄 Hybrid', c: 'badge-warning' }
  };

  const getRedirectUrl = (h: any): string => {
    return h.registration_url || h.website_url || '#';
  };

  return (
    <div className="page"><div className="container">
      <div className="page-header">
        <h1>🏆 Hackathon Hub</h1>
        <p>Discover, register, and compete in hackathons.</p>
      </div>
      
      <div className="flex justify-between items-center" style={{ marginBottom: 'var(--space-6)' }}>
        <div className="tabs" style={{ display: 'inline-flex' }}>
          {['all', 'featured', 'virtual', 'in_person', 'hybrid'].map(t => (
            <button key={t} className={`tab ${filter === t ? 'active' : ''}`} onClick={() => setFilter(t)}>{t === 'all' ? 'All' : t === 'featured' ? '⭐ Featured' : fmtBadge[t]?.l || t}</button>
          ))}
        </div>
        
        <div style={{ display: 'flex', alignItems: 'center', gap: 'var(--space-2)' }}>
          <span className="text-sm font-medium">Sort by:</span>
          <select className="input" style={{ width: 'auto', padding: '0.25rem 2rem 0.25rem 0.5rem', minHeight: '32px' }} value={ordering} onChange={(e) => setOrdering(e.target.value)}>
            <option value="-created_at">Recently Added</option>
            <option value="-start_date">Start Date (Desc)</option>
            <option value="start_date">Start Date (Asc)</option>
            <option value="-prize_pool">Prize Pool</option>
          </select>
        </div>
      </div>

      {loading ? (
        <div style={{ textAlign: 'center', padding: 'var(--space-8)' }}>Loading hackathons...</div>
      ) : (
        <div className="flex flex-col">
          <div className="grid grid-cols-2 gap-6">
            {filtered.length === 0 ? (
              <div style={{ gridColumn: '1 / -1', textAlign: 'center', padding: 'var(--space-8)' }}>No hackathons found.</div>
            ) : (
              filtered.map((h, i) => {
                const b = fmtBadge[h.format] || { l: h.format, c: 'badge-primary' };
                const redirectUrl = getRedirectUrl(h);
                return (
                  <motion.div key={h.id || h.slug} className="feature-card" initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: (i % 10) * 0.05 }}>
                    {h.is_featured && <div className="badge badge-warning" style={{ marginBottom: 'var(--space-3)' }}>⭐ Featured</div>}
                    <h3>{h.title}</h3>
                    <div className="text-sm text-muted" style={{ marginTop: 'var(--space-1)' }}>by {h.organizer_name || h.organizer} · {h.location || 'Online'}</div>
                    
                    {h.short_description && (
                      <p className="text-sm" style={{ marginTop: 'var(--space-2)', color: 'var(--color-text-secondary)', lineHeight: 1.6 }}>
                        {h.short_description}
                      </p>
                    )}
                    
                    <div className="flex gap-2" style={{ marginTop: 'var(--space-3)', flexWrap: 'wrap' }}>
                      <span className={`badge ${b.c}`}>{b.l}</span>
                      {h.eligibility && h.eligibility !== 'open' && (
                        <span className="badge badge-warning">{h.eligibility === 'students' ? '🎓 Students Only' : h.eligibility === 'professionals' ? '💼 Pros Only' : '✉️ Invite Only'}</span>
                      )}
                      {(h.tags || []).map((t: string) => <span key={t} className="badge badge-primary">{t}</span>)}
                    </div>

                    {/* Sponsors */}
                    {h.sponsors?.length > 0 && (
                      <div className="text-xs text-muted" style={{ marginTop: 'var(--space-3)' }}>
                        🤝 Sponsored by: {h.sponsors.join(', ')}
                      </div>
                    )}

                    <div className="flex justify-between items-center" style={{ marginTop: 'var(--space-4)', paddingTop: 'var(--space-3)', borderTop: '1px solid var(--color-border)' }}>
                      <div>
                        <div className="text-sm font-semibold" style={{ color: 'var(--color-success)' }}>
                          {h.prize_pool ? `💰 $${Number(h.prize_pool).toLocaleString()}` : 'No prize reported'}
                        </div>
                        <div className="text-xs text-muted">
                          👥 {h.participants_count || 0} participants · 📅 {h.start_date ? new Date(h.start_date).toLocaleDateString() : 'N/A'}
                        </div>
                        {h.registration_deadline && (
                          <div className="text-xs" style={{ color: 'var(--color-warning)', marginTop: '2px' }}>
                            ⏰ Register by {new Date(h.registration_deadline).toLocaleDateString()}
                          </div>
                        )}
                      </div>
                      <div className="flex flex-col gap-2">
                        <a href={redirectUrl} target="_blank" rel="noreferrer"
                          className="btn btn-primary btn-sm"
                          style={{ pointerEvents: redirectUrl === '#' ? 'none' : 'auto', opacity: redirectUrl === '#' ? 0.5 : 1 }}>
                          Register →
                        </a>
                        {h.website_url && h.website_url !== redirectUrl && (
                          <a href={h.website_url} target="_blank" rel="noreferrer" className="btn btn-ghost btn-sm">
                            🔗 Visit Site
                          </a>
                        )}
                      </div>
                    </div>
                  </motion.div>
                );
              })
            )}
          </div>
          
          {nextPage && (
            <div style={{ textAlign: 'center', marginTop: 'var(--space-8)' }}>
              <button 
                className="btn btn-secondary" 
                onClick={() => fetchHackathons(false)} 
                disabled={loadingMore}
              >
                {loadingMore ? 'Loading...' : 'Load More Hackathons'}
              </button>
            </div>
          )}
        </div>
      )}
    </div></div>
  );
}
