import { BrowserRouter, Routes, Route, Link, useLocation, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './AuthContext';
import { motion, AnimatePresence } from 'framer-motion';
import LandingPage from './pages/LandingPage';
import LoginPage from './pages/LoginPage';
import DashboardPage from './pages/DashboardPage';
import JobsPage from './pages/JobsPage';
import TrackerPage from './pages/TrackerPage';
import CommunityPage from './pages/CommunityPage';
import HackathonsPage from './pages/HackathonsPage';
import ProfilePage from './pages/ProfilePage';
import CompanyDashboardPage from './pages/CompanyDashboardPage';

function Navbar() {
  const { user, logout, isAuthenticated, isCompany } = useAuth();
  const location = useLocation();

  if (location.pathname === '/') return null;

  return (
    <nav className="navbar">
      <div className="container flex items-center justify-between">
        <Link to="/" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <span style={{ fontSize: '1.5rem' }}>🚀</span>
          <span style={{ fontWeight: 800, fontSize: '1.25rem', color: 'var(--color-text)' }}>
            Intern<span style={{ color: 'var(--color-primary-light)' }}>Flow</span>
          </span>
        </Link>
        
        <div className="flex items-center gap-1">
          {isAuthenticated ? (
            <>
              {isCompany ? (
                <>
                  <Link to="/company" className={`nav-link ${location.pathname === '/company' ? 'active' : ''}`}>
                    🏢 Dashboard
                  </Link>
                  <Link to="/jobs" className={`nav-link ${location.pathname === '/jobs' ? 'active' : ''}`}>
                    Jobs
                  </Link>
                  <Link to="/hackathons" className={`nav-link ${location.pathname === '/hackathons' ? 'active' : ''}`}>
                    Hackathons
                  </Link>
                </>
              ) : (
                <>
                  <Link to="/dashboard" className={`nav-link ${location.pathname === '/dashboard' ? 'active' : ''}`}>
                    Dashboard
                  </Link>
                  <Link to="/jobs" className={`nav-link ${location.pathname === '/jobs' ? 'active' : ''}`}>
                    Jobs
                  </Link>
                  <Link to="/tracker" className={`nav-link ${location.pathname === '/tracker' ? 'active' : ''}`}>
                    Tracker
                  </Link>
                  <Link to="/community" className={`nav-link ${location.pathname === '/community' ? 'active' : ''}`}>
                    Community
                  </Link>
                  <Link to="/hackathons" className={`nav-link ${location.pathname === '/hackathons' ? 'active' : ''}`}>
                    Hackathons
                  </Link>
                  <Link to="/profile" className={`nav-link ${location.pathname === '/profile' ? 'active' : ''}`}>
                    Profile
                  </Link>
                </>
              )}
              <div style={{ marginLeft: 'var(--space-2)', display: 'flex', alignItems: 'center', gap: 'var(--space-2)' }}>
                {isCompany && (
                  <span className="badge badge-warning" style={{ fontSize: 'var(--font-size-xs)' }}>
                    🏢 {user?.company_name || 'Company'}
                  </span>
                )}
                <button onClick={logout} className="btn btn-ghost btn-sm">
                  Logout
                </button>
              </div>
            </>
          ) : (
            <>
              <Link to="/login" className="btn btn-ghost btn-sm">Login</Link>
              <Link to="/login" className="btn btn-primary btn-sm">Sign Up</Link>
            </>
          )}
        </div>
      </div>
    </nav>
  );
}

function AnimatedRoutes() {
  const location = useLocation();
  const { isCompany } = useAuth();

  return (
    <AnimatePresence mode="wait">
      <motion.div
        key={location.pathname}
        initial={{ opacity: 0, y: 8 }}
        animate={{ opacity: 1, y: 0 }}
        exit={{ opacity: 0, y: -8 }}
        transition={{ duration: 0.25 }}
      >
        <Routes location={location}>
          <Route path="/" element={<LandingPage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/dashboard" element={isCompany ? <Navigate to="/company" replace /> : <DashboardPage />} />
          <Route path="/company" element={<CompanyDashboardPage />} />
          <Route path="/jobs" element={<JobsPage />} />
          <Route path="/tracker" element={<TrackerPage />} />
          <Route path="/community" element={<CommunityPage />} />
          <Route path="/hackathons" element={<HackathonsPage />} />
          <Route path="/profile" element={<ProfilePage />} />
        </Routes>
      </motion.div>
    </AnimatePresence>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <Navbar />
        <AnimatedRoutes />
      </AuthProvider>
    </BrowserRouter>
  );
}
