import { useAuth } from '../AuthContext';
import { motion } from 'framer-motion';

export default function ProfilePage() {
  const { user } = useAuth();
  const skills = ['Python', 'React', 'TypeScript', 'Django', 'Machine Learning', 'PostgreSQL', 'Docker', 'AWS'];

  return (
    <div className="page"><div className="container" style={{maxWidth:'800px'}}>
      <div className="page-header"><h1>👤 Your Profile</h1><p>Manage your professional profile and skills</p></div>
      <motion.div className="card" style={{marginBottom:'var(--space-6)'}} initial={{opacity:0,y:20}} animate={{opacity:1,y:0}}>
        <div className="flex items-center gap-4" style={{marginBottom:'var(--space-6)'}}>
          <div style={{width:80,height:80,borderRadius:'var(--radius-full)',background:'linear-gradient(135deg,var(--color-primary),var(--color-accent))',display:'flex',alignItems:'center',justifyContent:'center',fontSize:'2rem',fontWeight:800,color:'white'}}>
            {(user?.username || 'U')[0].toUpperCase()}
          </div>
          <div>
            <h2 className="font-bold text-xl">{user?.username || 'User'}</h2>
            <p className="text-muted">{user?.email || 'user@example.com'}</p>
            <span className="badge badge-primary" style={{marginTop:'var(--space-2)'}}>{user?.role || 'Student'}</span>
          </div>
        </div>
        <div className="grid grid-cols-2 gap-4">
          <div><label className="text-sm text-muted">University</label><p className="font-medium">{user?.university || 'Not set'}</p></div>
          <div><label className="text-sm text-muted">Graduation</label><p className="font-medium">{user?.graduation_year || 'Not set'}</p></div>
        </div>
      </motion.div>
      <motion.div className="card" initial={{opacity:0,y:20}} animate={{opacity:1,y:0}} transition={{delay:0.1}}>
        <h3 className="font-semibold" style={{marginBottom:'var(--space-4)'}}>🛠 Skills</h3>
        <div className="flex gap-2" style={{flexWrap:'wrap'}}>
          {skills.map(s=><span key={s} className="badge badge-primary">{s}</span>)}
        </div>
        <button className="btn btn-secondary btn-sm" style={{marginTop:'var(--space-4)'}}>+ Add Skills</button>
      </motion.div>
    </div></div>
  );
}
