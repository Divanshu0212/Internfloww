import { useState, useEffect } from 'react';
import { useAuth } from '../AuthContext';
import { profileAPI } from '../api';
import { motion, AnimatePresence } from 'framer-motion';

interface ProjectData {
  id?: number; title: string; description: string; bullet_points: string[];
  technologies: string[]; project_url: string; github_url: string;
  start_date: string; end_date: string; is_featured: boolean;
}

interface ExperienceData {
  id?: number; title: string; company: string; type: string; location: string;
  start_date: string; end_date: string; is_current: boolean; description: string;
  bullet_points: string[]; technologies: string[];
}

interface ProfileData {
  headline: string; professional_summary: string; major: string;
  portfolio_url: string; website_url: string; open_to_remote: boolean;
  certifications: string[]; languages: string[]; interests: string[];
}

export default function ProfilePage() {
  const { user } = useAuth();
  const [activeTab, setActiveTab] = useState<'overview' | 'edit' | 'projects' | 'experience' | 'skills'>('overview');
  const [profile, setProfile] = useState<any>(null);
  const [profileForm, setProfileForm] = useState<ProfileData>({
    headline: '', professional_summary: '', major: '',
    portfolio_url: '', website_url: '', open_to_remote: true,
    certifications: [], languages: [], interests: [],
  });
  const [projects, setProjects] = useState<ProjectData[]>([]);
  const [experiences, setExperiences] = useState<ExperienceData[]>([]);
  const [skills, setSkills] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [successMsg, setSuccessMsg] = useState('');
  const [showProjectForm, setShowProjectForm] = useState(false);
  const [showExpForm, setShowExpForm] = useState(false);
  const [showSkillForm, setShowSkillForm] = useState(false);

  // New project / experience form state
  const [newProject, setNewProject] = useState<ProjectData>({
    title: '', description: '', bullet_points: [], technologies: [],
    project_url: '', github_url: '', start_date: '', end_date: '', is_featured: false,
  });
  const [newExperience, setNewExperience] = useState<ExperienceData>({
    title: '', company: '', type: 'internship', location: '',
    start_date: '', end_date: '', is_current: false, description: '',
    bullet_points: [], technologies: [],
  });
  const [newSkill, setNewSkill] = useState({ name: '', proficiency: 'intermediate', years_experience: 0 });

  // Temp text fields for array editing
  const [bulletText, setBulletText] = useState('');
  const [techText, setTechText] = useState('');
  const [expBulletText, setExpBulletText] = useState('');
  const [expTechText, setExpTechText] = useState('');
  const [certText, setCertText] = useState('');
  const [langText, setLangText] = useState('');
  const [interestText, setInterestText] = useState('');

  useEffect(() => { loadProfile(); }, []);

  const loadProfile = async () => {
    try {
      const res = await profileAPI.getMe();
      const p = res.data;
      setProfile(p);
      setProfileForm({
        headline: p.headline || '', professional_summary: p.professional_summary || '',
        major: p.major || '', portfolio_url: p.portfolio_url || '',
        website_url: p.website_url || '', open_to_remote: p.open_to_remote ?? true,
        certifications: p.certifications || [], languages: p.languages || [],
        interests: p.interests || [],
      });
      setProjects(p.projects || []);
      setExperiences(p.experiences || []);
      setSkills(p.user_skills || []);
    } catch { }
    setLoading(false);
  };

  const saveProfile = async () => {
    setSaving(true); setSuccessMsg('');
    try {
      await profileAPI.update(profileForm);
      setSuccessMsg('✅ Profile updated!');
      loadProfile();
    } catch { }
    setSaving(false);
  };

  const addProject = async () => {
    setSaving(true);
    try {
      await profileAPI.addProject({
        ...newProject,
        bullet_points: bulletText.split('\n').filter(Boolean),
        technologies: techText.split(',').map(t => t.trim()).filter(Boolean),
        start_date: newProject.start_date || null,
        end_date: newProject.end_date || null,
      });
      setNewProject({ title: '', description: '', bullet_points: [], technologies: [], project_url: '', github_url: '', start_date: '', end_date: '', is_featured: false });
      setBulletText(''); setTechText('');
      setShowProjectForm(false);
      loadProfile();
      setSuccessMsg('✅ Project added!');
    } catch { }
    setSaving(false);
  };

  const deleteProject = async (id: number) => {
    try { await profileAPI.deleteProject(id); loadProfile(); } catch { }
  };

  const addExperience = async () => {
    setSaving(true);
    try {
      await profileAPI.addExperience({
        ...newExperience,
        bullet_points: expBulletText.split('\n').filter(Boolean),
        technologies: expTechText.split(',').map(t => t.trim()).filter(Boolean),
        end_date: newExperience.is_current ? null : newExperience.end_date || null,
      });
      setNewExperience({ title: '', company: '', type: 'internship', location: '', start_date: '', end_date: '', is_current: false, description: '', bullet_points: [], technologies: [] });
      setExpBulletText(''); setExpTechText('');
      setShowExpForm(false);
      loadProfile();
      setSuccessMsg('✅ Experience added!');
    } catch { }
    setSaving(false);
  };

  const deleteExperience = async (id: number) => {
    try { await profileAPI.deleteExperience(id); loadProfile(); } catch { }
  };

  const saveSkills = async () => {
    setSaving(true);
    try {
      const allSkills = [...skills.map((s: any) => ({
        name: s.skill?.name || s.name,
        proficiency: s.proficiency,
        years_experience: s.years_experience || 0,
      }))];
      if (newSkill.name.trim()) {
        allSkills.push({ name: newSkill.name.trim(), proficiency: newSkill.proficiency, years_experience: newSkill.years_experience });
      }
      await profileAPI.updateSkills(allSkills);
      setNewSkill({ name: '', proficiency: 'intermediate', years_experience: 0 });
      setShowSkillForm(false);
      loadProfile();
      setSuccessMsg('✅ Skills updated!');
    } catch { }
    setSaving(false);
  };

  const labelStyle: React.CSSProperties = {
    marginBottom: 'var(--space-1)', display: 'block',
    color: 'var(--color-text-secondary)', fontSize: 'var(--font-size-sm)', fontWeight: 500,
  };

  if (loading) return <div className="page"><div className="container text-center">Loading profile...</div></div>;

  return (
    <div className="page"><div className="container" style={{ maxWidth: '900px' }}>
      <div className="page-header"><h1>👤 Your Profile</h1><p>Manage your professional profile, projects, and skills</p></div>

      {/* Status Messages */}
      <AnimatePresence>
        {successMsg && (
          <motion.div initial={{ opacity: 0, y: -10 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0 }}
            style={{ padding: 'var(--space-3) var(--space-4)', background: 'rgba(16, 185, 129, 0.1)', border: '1px solid rgba(16, 185, 129, 0.3)', borderRadius: 'var(--radius-md)', color: 'var(--color-success)', fontSize: 'var(--font-size-sm)', marginBottom: 'var(--space-4)' }}>
            {successMsg}
          </motion.div>
        )}
      </AnimatePresence>

      {/* Profile Header Card */}
      <motion.div className="card" style={{ marginBottom: 'var(--space-6)' }} initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}>
        <div className="flex items-center gap-4" style={{ marginBottom: 'var(--space-4)' }}>
          <div style={{ width: 80, height: 80, borderRadius: 'var(--radius-full)', background: 'linear-gradient(135deg,var(--color-primary),var(--color-accent))', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '2rem', fontWeight: 800, color: 'white', flexShrink: 0 }}>
            {(user?.username || 'U')[0].toUpperCase()}
          </div>
          <div style={{ flex: 1 }}>
            <h2 className="font-bold text-xl">{user?.username || 'User'}</h2>
            <p className="text-muted">{user?.email}</p>
            {profile?.headline && <p style={{ marginTop: 'var(--space-1)', color: 'var(--color-text-secondary)' }}>{profile.headline}</p>}
            <div className="flex gap-2" style={{ marginTop: 'var(--space-2)' }}>
              <span className="badge badge-primary">{user?.role || 'Student'}</span>
              {user?.university && <span className="badge badge-info">🎓 {user.university}</span>}
              {profile?.open_to_remote && <span className="badge badge-success">🏠 Open to Remote</span>}
            </div>
          </div>
        </div>
        {profile?.professional_summary && (
          <div style={{ padding: 'var(--space-4)', background: 'rgba(255,255,255,0.03)', borderRadius: 'var(--radius-md)', borderLeft: '3px solid var(--color-primary)' }}>
            <div className="text-xs font-semibold text-muted" style={{ marginBottom: 'var(--space-1)' }}>PROFESSIONAL SUMMARY</div>
            <p style={{ fontSize: 'var(--font-size-sm)', lineHeight: 1.7 }}>{profile.professional_summary}</p>
          </div>
        )}
      </motion.div>

      {/* Tab Navigation */}
      <div className="tabs" style={{ marginBottom: 'var(--space-6)', display: 'inline-flex' }}>
        {(['overview', 'edit', 'projects', 'experience', 'skills'] as const).map(t => (
          <button key={t} className={`tab ${activeTab === t ? 'active' : ''}`} onClick={() => { setActiveTab(t); setSuccessMsg(''); }}>
            {t === 'overview' ? '📋 Overview' : t === 'edit' ? '✏️ Edit Profile' : t === 'projects' ? `🛠 Projects (${projects.length})` : t === 'experience' ? `💼 Experience (${experiences.length})` : `⚡ Skills (${skills.length})`}
          </button>
        ))}
      </div>

      {/* Overview Tab */}
      {activeTab === 'overview' && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="flex flex-col gap-4">
          {/* Skills */}
          <div className="card">
            <h3 className="font-semibold" style={{ marginBottom: 'var(--space-3)' }}>⚡ Skills</h3>
            <div className="flex gap-2" style={{ flexWrap: 'wrap' }}>
              {skills.length > 0 ? skills.map((s: any) => (
                <span key={s.id || s.skill?.name} className="badge badge-primary">{s.skill?.name || s.name} · {s.proficiency}</span>
              )) : <span className="text-muted text-sm">No skills added yet. Go to Skills tab to add some!</span>}
            </div>
          </div>

          {/* Projects */}
          <div className="card">
            <h3 className="font-semibold" style={{ marginBottom: 'var(--space-3)' }}>🛠 Projects</h3>
            {projects.length > 0 ? projects.map((p: any) => (
              <div key={p.id} style={{ padding: 'var(--space-3) 0', borderBottom: '1px solid var(--color-border)' }}>
                <div className="flex justify-between items-center">
                  <h4 className="font-medium">{p.title} {p.is_featured && <span className="badge badge-warning" style={{ marginLeft: 'var(--space-2)' }}>⭐</span>}</h4>
                  <div className="flex gap-2">
                    {p.project_url && <a href={p.project_url} target="_blank" rel="noreferrer" className="btn btn-ghost btn-sm">🔗 Live</a>}
                    {p.github_url && <a href={p.github_url} target="_blank" rel="noreferrer" className="btn btn-ghost btn-sm">🐙 GitHub</a>}
                  </div>
                </div>
                {p.description && <p className="text-sm text-muted" style={{ marginTop: 'var(--space-1)' }}>{p.description}</p>}
                {p.bullet_points?.length > 0 && (
                  <ul style={{ marginTop: 'var(--space-2)', paddingLeft: 'var(--space-5)' }}>
                    {p.bullet_points.map((bp: string, i: number) => <li key={i} className="text-sm" style={{ marginBottom: 'var(--space-1)', color: 'var(--color-text-secondary)' }}>• {bp}</li>)}
                  </ul>
                )}
                {(p.technologies?.length > 0) && (
                  <div className="flex gap-1" style={{ marginTop: 'var(--space-2)', flexWrap: 'wrap' }}>
                    {p.technologies.map((t: string) => <span key={t} className="badge badge-info">{t}</span>)}
                  </div>
                )}
              </div>
            )) : <span className="text-muted text-sm">No projects added yet.</span>}
          </div>

          {/* Experience */}
          <div className="card">
            <h3 className="font-semibold" style={{ marginBottom: 'var(--space-3)' }}>💼 Experience</h3>
            {experiences.length > 0 ? experiences.map((exp: any) => (
              <div key={exp.id} style={{ padding: 'var(--space-3) 0', borderBottom: '1px solid var(--color-border)' }}>
                <div className="flex justify-between">
                  <div>
                    <h4 className="font-medium">{exp.title}</h4>
                    <p className="text-sm text-muted">{exp.company} · {exp.location} · <span className="badge badge-primary">{exp.type}</span></p>
                  </div>
                  <div className="text-xs text-muted">{exp.start_date} – {exp.is_current ? 'Present' : exp.end_date}</div>
                </div>
                {exp.description && <p className="text-sm" style={{ marginTop: 'var(--space-2)', color: 'var(--color-text-secondary)' }}>{exp.description}</p>}
                {exp.bullet_points?.length > 0 && (
                  <ul style={{ marginTop: 'var(--space-2)', paddingLeft: 'var(--space-5)' }}>
                    {exp.bullet_points.map((bp: string, i: number) => <li key={i} className="text-sm" style={{ marginBottom: 'var(--space-1)', color: 'var(--color-text-secondary)' }}>• {bp}</li>)}
                  </ul>
                )}
                {exp.technologies?.length > 0 && (
                  <div className="flex gap-1" style={{ marginTop: 'var(--space-2)', flexWrap: 'wrap' }}>
                    {exp.technologies.map((t: string) => <span key={t} className="badge badge-info">{t}</span>)}
                  </div>
                )}
              </div>
            )) : <span className="text-muted text-sm">No experience added yet.</span>}
          </div>
        </motion.div>
      )}

      {/* Edit Profile Tab */}
      {activeTab === 'edit' && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
          <div className="card">
            <div className="flex flex-col gap-4">
              <div><label style={labelStyle}>Headline</label><input className="input" placeholder="Full-Stack Developer | AI Enthusiast" value={profileForm.headline} onChange={e => setProfileForm(p => ({ ...p, headline: e.target.value }))} /></div>
              <div><label style={labelStyle}>Professional Summary</label><textarea className="input" rows={4} placeholder="A brief summary of your professional background, goals, and key skills..." value={profileForm.professional_summary} onChange={e => setProfileForm(p => ({ ...p, professional_summary: e.target.value }))} style={{ resize: 'vertical' }} /></div>
              <div className="grid grid-cols-2 gap-4">
                <div><label style={labelStyle}>Major</label><input className="input" placeholder="Computer Science" value={profileForm.major} onChange={e => setProfileForm(p => ({ ...p, major: e.target.value }))} /></div>
                <div style={{ display: 'flex', alignItems: 'flex-end' }}>
                  <label style={{ display: 'flex', alignItems: 'center', gap: 'var(--space-2)', cursor: 'pointer', color: 'var(--color-text)' }}>
                    <input type="checkbox" checked={profileForm.open_to_remote} onChange={e => setProfileForm(p => ({ ...p, open_to_remote: e.target.checked }))} style={{ width: 18, height: 18, accentColor: 'var(--color-primary)' }} />
                    🏠 Open to remote
                  </label>
                </div>
              </div>
              <div className="grid grid-cols-2 gap-4">
                <div><label style={labelStyle}>Portfolio URL</label><input className="input" placeholder="https://portfolio.com" value={profileForm.portfolio_url} onChange={e => setProfileForm(p => ({ ...p, portfolio_url: e.target.value }))} /></div>
                <div><label style={labelStyle}>Website URL</label><input className="input" placeholder="https://myblog.dev" value={profileForm.website_url} onChange={e => setProfileForm(p => ({ ...p, website_url: e.target.value }))} /></div>
              </div>

              {/* Certifications */}
              <div>
                <label style={labelStyle}>Certifications</label>
                <div className="flex gap-2" style={{ flexWrap: 'wrap', marginBottom: 'var(--space-2)' }}>
                  {profileForm.certifications.map((c, i) => (
                    <span key={i} className="badge badge-success" style={{ cursor: 'pointer' }} onClick={() => setProfileForm(p => ({ ...p, certifications: p.certifications.filter((_, idx) => idx !== i) }))}>
                      {c} ✕
                    </span>
                  ))}
                </div>
                <div className="flex gap-2">
                  <input className="input" placeholder="AWS Solutions Architect" value={certText} onChange={e => setCertText(e.target.value)} onKeyDown={e => { if (e.key === 'Enter') { e.preventDefault(); if (certText.trim()) { setProfileForm(p => ({ ...p, certifications: [...p.certifications, certText.trim()] })); setCertText(''); } } }} />
                  <button type="button" className="btn btn-secondary btn-sm" onClick={() => { if (certText.trim()) { setProfileForm(p => ({ ...p, certifications: [...p.certifications, certText.trim()] })); setCertText(''); } }}>Add</button>
                </div>
              </div>

              {/* Languages */}
              <div>
                <label style={labelStyle}>Languages</label>
                <div className="flex gap-2" style={{ flexWrap: 'wrap', marginBottom: 'var(--space-2)' }}>
                  {profileForm.languages.map((l, i) => (
                    <span key={i} className="badge badge-info" style={{ cursor: 'pointer' }} onClick={() => setProfileForm(p => ({ ...p, languages: p.languages.filter((_, idx) => idx !== i) }))}>
                      {l} ✕
                    </span>
                  ))}
                </div>
                <div className="flex gap-2">
                  <input className="input" placeholder="English, Hindi, Spanish..." value={langText} onChange={e => setLangText(e.target.value)} onKeyDown={e => { if (e.key === 'Enter') { e.preventDefault(); if (langText.trim()) { setProfileForm(p => ({ ...p, languages: [...p.languages, langText.trim()] })); setLangText(''); } } }} />
                  <button type="button" className="btn btn-secondary btn-sm" onClick={() => { if (langText.trim()) { setProfileForm(p => ({ ...p, languages: [...p.languages, langText.trim()] })); setLangText(''); } }}>Add</button>
                </div>
              </div>

              {/* Interests */}
              <div>
                <label style={labelStyle}>Interests</label>
                <div className="flex gap-2" style={{ flexWrap: 'wrap', marginBottom: 'var(--space-2)' }}>
                  {profileForm.interests.map((i, idx) => (
                    <span key={idx} className="badge badge-warning" style={{ cursor: 'pointer' }} onClick={() => setProfileForm(p => ({ ...p, interests: p.interests.filter((_, j) => j !== idx) }))}>
                      {i} ✕
                    </span>
                  ))}
                </div>
                <div className="flex gap-2">
                  <input className="input" placeholder="Machine Learning, Web Development..." value={interestText} onChange={e => setInterestText(e.target.value)} onKeyDown={e => { if (e.key === 'Enter') { e.preventDefault(); if (interestText.trim()) { setProfileForm(p => ({ ...p, interests: [...p.interests, interestText.trim()] })); setInterestText(''); } } }} />
                  <button type="button" className="btn btn-secondary btn-sm" onClick={() => { if (interestText.trim()) { setProfileForm(p => ({ ...p, interests: [...p.interests, interestText.trim()] })); setInterestText(''); } }}>Add</button>
                </div>
              </div>

              <button className="btn btn-primary" onClick={saveProfile} disabled={saving}>{saving ? 'Saving...' : '💾 Save Profile'}</button>
            </div>
          </div>
        </motion.div>
      )}

      {/* Projects Tab */}
      {activeTab === 'projects' && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="flex flex-col gap-4">
          <button className="btn btn-primary" onClick={() => setShowProjectForm(!showProjectForm)}>
            {showProjectForm ? '✕ Cancel' : '➕ Add Project'}
          </button>

          <AnimatePresence>
            {showProjectForm && (
              <motion.div initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }} exit={{ opacity: 0, height: 0 }} className="card">
                <h3 className="font-semibold" style={{ marginBottom: 'var(--space-4)' }}>New Project</h3>
                <div className="flex flex-col gap-3">
                  <div><label style={labelStyle}>Title *</label><input className="input" value={newProject.title} onChange={e => setNewProject(p => ({ ...p, title: e.target.value }))} placeholder="My Awesome Project" /></div>
                  <div><label style={labelStyle}>Description</label><textarea className="input" rows={2} value={newProject.description} onChange={e => setNewProject(p => ({ ...p, description: e.target.value }))} placeholder="Brief project description" style={{ resize: 'vertical' }} /></div>
                  <div><label style={labelStyle}>Bullet Points (one per line)</label><textarea className="input" rows={4} value={bulletText} onChange={e => setBulletText(e.target.value)} placeholder={"Built REST APIs serving 10K+ requests/day\nImplemented real-time chat with WebSockets\nReduced load time by 40% with code splitting"} style={{ resize: 'vertical' }} /></div>
                  <div><label style={labelStyle}>Technologies (comma-separated)</label><input className="input" value={techText} onChange={e => setTechText(e.target.value)} placeholder="React, Node.js, PostgreSQL" /></div>
                  <div className="grid grid-cols-2 gap-4">
                    <div><label style={labelStyle}>Live URL</label><input className="input" value={newProject.project_url} onChange={e => setNewProject(p => ({ ...p, project_url: e.target.value }))} placeholder="https://myproject.com" /></div>
                    <div><label style={labelStyle}>GitHub URL</label><input className="input" value={newProject.github_url} onChange={e => setNewProject(p => ({ ...p, github_url: e.target.value }))} placeholder="https://github.com/user/repo" /></div>
                  </div>
                  <div className="grid grid-cols-2 gap-4">
                    <div><label style={labelStyle}>Start Date</label><input className="input" type="date" value={newProject.start_date} onChange={e => setNewProject(p => ({ ...p, start_date: e.target.value }))} /></div>
                    <div><label style={labelStyle}>End Date</label><input className="input" type="date" value={newProject.end_date} onChange={e => setNewProject(p => ({ ...p, end_date: e.target.value }))} /></div>
                  </div>
                  <label style={{ display: 'flex', alignItems: 'center', gap: 'var(--space-2)', cursor: 'pointer', color: 'var(--color-text)' }}>
                    <input type="checkbox" checked={newProject.is_featured} onChange={e => setNewProject(p => ({ ...p, is_featured: e.target.checked }))} style={{ width: 18, height: 18, accentColor: 'var(--color-warning)' }} />
                    ⭐ Mark as featured project
                  </label>
                  <button className="btn btn-primary" onClick={addProject} disabled={saving || !newProject.title}>{saving ? 'Adding...' : 'Add Project'}</button>
                </div>
              </motion.div>
            )}
          </AnimatePresence>

          {projects.map((p: any) => (
            <div key={p.id} className="card">
              <div className="flex justify-between items-center">
                <div>
                  <h4 className="font-semibold">{p.title} {p.is_featured && <span className="badge badge-warning">⭐</span>}</h4>
                  {p.description && <p className="text-sm text-muted">{p.description}</p>}
                </div>
                <div className="flex gap-2">
                  {p.project_url && <a href={p.project_url} target="_blank" rel="noreferrer" className="btn btn-ghost btn-sm">🔗</a>}
                  {p.github_url && <a href={p.github_url} target="_blank" rel="noreferrer" className="btn btn-ghost btn-sm">🐙</a>}
                  <button className="btn btn-ghost btn-sm" onClick={() => deleteProject(p.id)} style={{ color: 'var(--color-danger)' }}>🗑</button>
                </div>
              </div>
              {p.bullet_points?.length > 0 && (
                <ul style={{ marginTop: 'var(--space-2)', paddingLeft: 'var(--space-5)' }}>
                  {p.bullet_points.map((bp: string, i: number) => <li key={i} className="text-sm" style={{ color: 'var(--color-text-secondary)', marginBottom: '2px' }}>• {bp}</li>)}
                </ul>
              )}
              {p.technologies?.length > 0 && (
                <div className="flex gap-1" style={{ marginTop: 'var(--space-2)', flexWrap: 'wrap' }}>
                  {p.technologies.map((t: string) => <span key={t} className="badge badge-info">{t}</span>)}
                </div>
              )}
            </div>
          ))}
        </motion.div>
      )}

      {/* Experience Tab */}
      {activeTab === 'experience' && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="flex flex-col gap-4">
          <button className="btn btn-primary" onClick={() => setShowExpForm(!showExpForm)}>
            {showExpForm ? '✕ Cancel' : '➕ Add Experience'}
          </button>

          <AnimatePresence>
            {showExpForm && (
              <motion.div initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }} exit={{ opacity: 0, height: 0 }} className="card">
                <h3 className="font-semibold" style={{ marginBottom: 'var(--space-4)' }}>New Experience</h3>
                <div className="flex flex-col gap-3">
                  <div className="grid grid-cols-2 gap-4">
                    <div><label style={labelStyle}>Title *</label><input className="input" value={newExperience.title} onChange={e => setNewExperience(p => ({ ...p, title: e.target.value }))} placeholder="Software Engineering Intern" /></div>
                    <div><label style={labelStyle}>Company *</label><input className="input" value={newExperience.company} onChange={e => setNewExperience(p => ({ ...p, company: e.target.value }))} placeholder="Google" /></div>
                  </div>
                  <div className="grid grid-cols-2 gap-4">
                    <div><label style={labelStyle}>Type</label><select className="input" value={newExperience.type} onChange={e => setNewExperience(p => ({ ...p, type: e.target.value }))}><option value="internship">Internship</option><option value="full_time">Full-Time</option><option value="part_time">Part-Time</option><option value="freelance">Freelance</option><option value="project">Project</option></select></div>
                    <div><label style={labelStyle}>Location</label><input className="input" value={newExperience.location} onChange={e => setNewExperience(p => ({ ...p, location: e.target.value }))} placeholder="San Francisco, CA" /></div>
                  </div>
                  <div className="grid grid-cols-2 gap-4">
                    <div><label style={labelStyle}>Start Date *</label><input className="input" type="date" value={newExperience.start_date} onChange={e => setNewExperience(p => ({ ...p, start_date: e.target.value }))} /></div>
                    <div>
                      <label style={labelStyle}>End Date</label>
                      <input className="input" type="date" value={newExperience.end_date} onChange={e => setNewExperience(p => ({ ...p, end_date: e.target.value }))} disabled={newExperience.is_current} />
                    </div>
                  </div>
                  <label style={{ display: 'flex', alignItems: 'center', gap: 'var(--space-2)', cursor: 'pointer', color: 'var(--color-text)' }}>
                    <input type="checkbox" checked={newExperience.is_current} onChange={e => setNewExperience(p => ({ ...p, is_current: e.target.checked }))} style={{ width: 18, height: 18, accentColor: 'var(--color-primary)' }} />
                    Currently working here
                  </label>
                  <div><label style={labelStyle}>Description</label><textarea className="input" rows={2} value={newExperience.description} onChange={e => setNewExperience(p => ({ ...p, description: e.target.value }))} placeholder="Brief overview of your role" style={{ resize: 'vertical' }} /></div>
                  <div><label style={labelStyle}>Key Achievements (one per line)</label><textarea className="input" rows={4} value={expBulletText} onChange={e => setExpBulletText(e.target.value)} placeholder={"Developed microservices handling 1M+ requests/day\nReduced API latency by 35%\nLed a team of 4 engineers"} style={{ resize: 'vertical' }} /></div>
                  <div><label style={labelStyle}>Technologies (comma-separated)</label><input className="input" value={expTechText} onChange={e => setExpTechText(e.target.value)} placeholder="Python, Django, AWS" /></div>
                  <button className="btn btn-primary" onClick={addExperience} disabled={saving || !newExperience.title || !newExperience.company || !newExperience.start_date}>
                    {saving ? 'Adding...' : 'Add Experience'}
                  </button>
                </div>
              </motion.div>
            )}
          </AnimatePresence>

          {experiences.map((exp: any) => (
            <div key={exp.id} className="card">
              <div className="flex justify-between items-center">
                <div>
                  <h4 className="font-semibold">{exp.title}</h4>
                  <p className="text-sm text-muted">{exp.company} · {exp.location}</p>
                  <div className="flex gap-2" style={{ marginTop: 'var(--space-1)' }}>
                    <span className="badge badge-primary">{exp.type}</span>
                    <span className="text-xs text-muted">{exp.start_date} – {exp.is_current ? 'Present' : exp.end_date}</span>
                  </div>
                </div>
                <button className="btn btn-ghost btn-sm" onClick={() => deleteExperience(exp.id)} style={{ color: 'var(--color-danger)' }}>🗑</button>
              </div>
              {exp.description && <p className="text-sm" style={{ marginTop: 'var(--space-2)', color: 'var(--color-text-secondary)' }}>{exp.description}</p>}
              {exp.bullet_points?.length > 0 && (
                <ul style={{ marginTop: 'var(--space-2)', paddingLeft: 'var(--space-5)' }}>
                  {exp.bullet_points.map((bp: string, i: number) => <li key={i} className="text-sm" style={{ color: 'var(--color-text-secondary)', marginBottom: '2px' }}>• {bp}</li>)}
                </ul>
              )}
              {exp.technologies?.length > 0 && (
                <div className="flex gap-1" style={{ marginTop: 'var(--space-2)', flexWrap: 'wrap' }}>
                  {exp.technologies.map((t: string) => <span key={t} className="badge badge-info">{t}</span>)}
                </div>
              )}
            </div>
          ))}
        </motion.div>
      )}

      {/* Skills Tab */}
      {activeTab === 'skills' && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="flex flex-col gap-4">
          <div className="card">
            <h3 className="font-semibold" style={{ marginBottom: 'var(--space-4)' }}>Your Skills</h3>
            <div className="flex flex-col gap-3">
              {skills.map((s: any, i: number) => (
                <div key={s.id || i} className="flex items-center gap-3" style={{ padding: 'var(--space-2) 0', borderBottom: '1px solid var(--color-border)' }}>
                  <span className="font-medium" style={{ flex: 1 }}>{s.skill?.name || s.name}</span>
                  <span className="badge badge-primary">{s.proficiency}</span>
                  <span className="text-xs text-muted">{s.years_experience} yrs</span>
                </div>
              ))}
            </div>

            <div style={{ marginTop: 'var(--space-4)', paddingTop: 'var(--space-4)', borderTop: '1px solid var(--color-border)' }}>
              <button className="btn btn-secondary btn-sm" onClick={() => setShowSkillForm(!showSkillForm)} style={{ marginBottom: 'var(--space-3)' }}>
                {showSkillForm ? '✕ Cancel' : '➕ Add Skill'}
              </button>

              <AnimatePresence>
                {showSkillForm && (
                  <motion.div initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }} exit={{ opacity: 0, height: 0 }}>
                    <div className="grid grid-cols-3 gap-3" style={{ marginBottom: 'var(--space-3)' }}>
                      <input className="input" placeholder="Skill name" value={newSkill.name} onChange={e => setNewSkill(p => ({ ...p, name: e.target.value }))} />
                      <select className="input" value={newSkill.proficiency} onChange={e => setNewSkill(p => ({ ...p, proficiency: e.target.value }))}>
                        <option value="beginner">Beginner</option>
                        <option value="intermediate">Intermediate</option>
                        <option value="advanced">Advanced</option>
                        <option value="expert">Expert</option>
                      </select>
                      <input className="input" type="number" placeholder="Years" min="0" step="0.5" value={newSkill.years_experience} onChange={e => setNewSkill(p => ({ ...p, years_experience: Number(e.target.value) }))} />
                    </div>
                    <button className="btn btn-primary btn-sm" onClick={saveSkills} disabled={saving}>{saving ? 'Saving...' : 'Save Skills'}</button>
                  </motion.div>
                )}
              </AnimatePresence>
            </div>
          </div>
        </motion.div>
      )}

    </div></div>
  );
}
