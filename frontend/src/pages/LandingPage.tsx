import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';

const features = [
  {
    icon: '🤖',
    iconClass: 'feature-icon-primary',
    title: 'ML-Powered Match Scores',
    desc: 'BERT semantic matching + collaborative filtering gives you a 0-100 match score for every role, broken down across skills, success probability, and culture fit.',
  },
  {
    icon: '📊',
    iconClass: 'feature-icon-accent',
    title: 'Kanban Application Tracker',
    desc: 'Drag-and-drop board to track every application from Wishlist → Applied → Screening → Technical → Final → Offer. Auto-status detection with email parsing.',
  },
  {
    icon: '🤝',
    iconClass: 'feature-icon-success',
    title: 'Community & Insider Intel',
    desc: 'Per-company forums, verified intern badges, anonymous salary threads, interview experience reports, and recruiter AMA events — all in one place.',
  },
  {
    icon: '🏆',
    iconClass: 'feature-icon-warning',
    title: 'Hackathon Hub',
    desc: 'Discover, register, and compete in hackathons from MLH, Devpost, and company-hosted events. Team formation engine matches you by skill and timezone.',
  },
  {
    icon: '📈',
    iconClass: 'feature-icon-primary',
    title: 'Analytics & Insights',
    desc: 'Personal funnel analytics, activity heatmaps, resume strength scoring, response rate benchmarks, and market intelligence on hiring trends.',
  },
  {
    icon: '🎓',
    iconClass: 'feature-icon-accent',
    title: 'Prep Kits & Resources',
    desc: 'Company-specific question banks, coding challenge archives, mock interview scheduling, system design canvas, and offer evaluation tools.',
  },
];

const stats = [
  { value: '50K+', label: 'Active Users' },
  { value: '12K+', label: 'Jobs Listed' },
  { value: '85%', label: 'Match Accuracy' },
  { value: '200+', label: 'Partner Companies' },
];

export default function LandingPage() {
  return (
    <div>
      {/* Navbar */}
      <nav className="navbar">
        <div className="container flex items-center justify-between">
          <Link to="/" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <span style={{ fontSize: '1.5rem' }}>🚀</span>
            <span style={{ fontWeight: 800, fontSize: '1.25rem', color: 'var(--color-text)' }}>
              Intern<span style={{ color: 'var(--color-primary-light)' }}>Flow</span>
            </span>
          </Link>
          <div className="flex items-center gap-2">
            <Link to="/login" className="btn btn-ghost">Login</Link>
            <Link to="/login" className="btn btn-primary">Get Started Free</Link>
          </div>
        </div>
      </nav>

      {/* Hero */}
      <section className="hero">
        <div className="container">
          <motion.h1
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7 }}
          >
            Your Career,{' '}
            <span className="gradient-text">Supercharged</span>
          </motion.h1>
          <motion.p
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7, delay: 0.2 }}
          >
            The all-in-one career launchpad that replaces Handshake, LinkedIn, Glassdoor, and Devpost.
            ML-powered job matching, real-time tracking, and community-driven insights — built for students.
          </motion.p>
          <motion.div
            className="flex items-center justify-center gap-4"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7, delay: 0.4 }}
          >
            <Link to="/login" className="btn btn-primary btn-lg">
              🚀 Start Your Journey
            </Link>
            <Link to="/jobs" className="btn btn-secondary btn-lg">
              Browse Jobs
            </Link>
          </motion.div>
        </div>
      </section>

      {/* Stats */}
      <section style={{ padding: 'var(--space-12) 0' }}>
        <div className="container">
          <div className="grid grid-cols-4 gap-6">
            {stats.map((s, i) => (
              <motion.div
                key={s.label}
                className="stat-card"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.1 * i + 0.5 }}
              >
                <div className="stat-value">{s.value}</div>
                <div className="stat-label">{s.label}</div>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* Features */}
      <section style={{ padding: 'var(--space-16) 0' }}>
        <div className="container">
          <div className="text-center" style={{ marginBottom: 'var(--space-12)' }}>
            <h2 style={{ fontSize: 'var(--font-size-3xl)', fontWeight: 800, letterSpacing: '-0.02em' }}>
              Everything You Need, <span style={{ color: 'var(--color-primary-light)' }}>One Platform</span>
            </h2>
            <p className="text-muted text-lg" style={{ maxWidth: '600px', margin: 'var(--space-3) auto 0' }}>
              Stop juggling 10 websites. InternFlow unifies job search, tracking, community, hackathons, and analytics into a single intelligent platform.
            </p>
          </div>
          <div className="grid grid-cols-3 gap-6">
            {features.map((f, i) => (
              <motion.div
                key={f.title}
                className="feature-card"
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.1 }}
              >
                <div className={`feature-icon ${f.iconClass}`}>{f.icon}</div>
                <h3>{f.title}</h3>
                <p>{f.desc}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section style={{ padding: 'var(--space-20) 0' }}>
        <div className="container text-center">
          <motion.div
            className="card-glass"
            style={{ padding: 'var(--space-16)', maxWidth: '800px', margin: '0 auto' }}
            initial={{ opacity: 0, scale: 0.95 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true }}
          >
            <h2 style={{ fontSize: 'var(--font-size-3xl)', fontWeight: 800, marginBottom: 'var(--space-3)' }}>
              Ready to Launch Your Career?
            </h2>
            <p className="text-muted text-lg" style={{ marginBottom: 'var(--space-8)' }}>
              Join thousands of students who've landed their dream internships with InternFlow.
            </p>
            <div className="flex items-center justify-center gap-4">
              <Link to="/login" className="btn btn-primary btn-lg">Create Free Account</Link>
              <Link to="/jobs" className="btn btn-accent btn-lg">Explore Jobs</Link>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Footer */}
      <footer className="footer">
        <div className="container text-center">
          <p>Built for students. Powered by community. Driven by data.</p>
          <p style={{ marginTop: 'var(--space-2)', color: 'var(--color-text-muted)' }}>
            © 2025 InternFlow. All rights reserved.
          </p>
        </div>
      </footer>
    </div>
  );
}
