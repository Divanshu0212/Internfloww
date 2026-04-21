import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { hackathonAPI } from '../api';

export default function HackathonsPage() {
  const [filter, setFilter] = useState('all');
  const [hackathons, setHackathons] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchHackathons = async () => {
      try {
        setLoading(true);
        const response = await hackathonAPI.list();
        setHackathons(response.data.results || response.data);
      } catch (error) {
        console.error("Failed to load hackathons", error);
      } finally {
        setLoading(false);
      }
    };
    fetchHackathons();
  }, []);

  const filtered = filter === 'all' 
    ? hackathons 
    : filter === 'featured' 
      ? hackathons.filter(h => h.is_featured) 
      : hackathons.filter(h => h.format === filter);

  const fmtBadge: Record<string,{l:string,c:string}> = { 
    virtual:{l:'🌐 Virtual',c:'badge-info'}, 
    in_person:{l:'📍 In-Person',c:'badge-success'}, 
    hybrid:{l:'🔄 Hybrid',c:'badge-warning'} 
  };

  return (
    <div className="page"><div className="container">
      <div className="page-header"><h1>🏆 Hackathon Hub</h1><p>Discover, register, and compete in hackathons.</p></div>
      <div className="tabs" style={{marginBottom:'var(--space-6)',display:'inline-flex'}}>
        {['all','featured','virtual','in_person','hybrid'].map(t=>(
          <button key={t} className={`tab ${filter===t?'active':''}`} onClick={()=>setFilter(t)}>{t==='all'?'All':t==='featured'?'⭐ Featured':fmtBadge[t]?.l||t}</button>
        ))}
      </div>
      
      {loading ? (
        <div style={{ textAlign: 'center', padding: 'var(--space-8)' }}>Loading hackathons...</div>
      ) : (
        <div className="grid grid-cols-2 gap-6">
          {filtered.length === 0 ? (
            <div style={{ gridColumn: '1 / -1', textAlign: 'center', padding: 'var(--space-8)' }}>No hackathons found.</div>
          ) : (
            filtered.map((h,i)=>{
              const b=fmtBadge[h.format]||{l:h.format,c:'badge-primary'};
              return(
              <motion.div key={h.id || h.slug} className="feature-card" initial={{opacity:0,y:10}} animate={{opacity:1,y:0}} transition={{delay:i*0.05}}>
                {h.is_featured&&<div className="badge badge-warning" style={{marginBottom:'var(--space-3)'}}>⭐ Featured</div>}
                <h3>{h.title}</h3>
                <div className="text-sm text-muted" style={{marginTop:'var(--space-1)'}}>by {h.organizer_name || h.organizer} · {h.location || 'Online'}</div>
                <div className="flex gap-2" style={{marginTop:'var(--space-3)', flexWrap: 'wrap'}}>
                  <span className={`badge ${b.c}`}>{b.l}</span>
                  {(h.tags || []).map((t: string)=><span key={t} className="badge badge-primary">{t}</span>)}
                </div>
                <div className="flex justify-between items-center" style={{marginTop:'var(--space-4)',paddingTop:'var(--space-3)',borderTop:'1px solid var(--color-border)'}}>
                  <div>
                    <div className="text-sm font-semibold" style={{color:'var(--color-success)'}}>
                      {h.prize_pool ? `💰 $${h.prize_pool.toLocaleString()}` : 'No prize reported'}
                    </div>
                    <div className="text-xs text-muted">👥 {h.participants_count || 0} participants · 📅 {h.start_date ? new Date(h.start_date).toLocaleDateString() : 'N/A'}</div>
                  </div>
                  <a href={h.website_url || '#'} target="_blank" rel="noreferrer" className="btn btn-primary btn-sm">Register</a>
                </div>
              </motion.div>
            );})
          )}
        </div>
      )}
    </div></div>
  );
}
