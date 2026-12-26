import { Link } from 'react-router'

import {
  Wallet,
  IndianRupee,
  TrendingUp,
  BriefcaseBusiness,
  ArrowRight,
} from 'lucide-react'

import SummaryCard from '../components/SummaryCard.jsx'

function Dashboard() {
  return (
    <>
      <header className="topbar">
        <h1>Dashboard</h1>
        <p>Welcome back. Here's your investment overview.</p>
      </header>

      <section
        className="summary-cards"
        aria-label="Portfolio summary"
      >
        <SummaryCard
          title="Total Portfolio Value"
          value="₹0.00"
          icon={Wallet}
          variant="teal"
        />

        <SummaryCard
          title="Total Investment"
          value="₹0.00"
          icon={IndianRupee}
          variant="blue"
        />

        <SummaryCard
          title="Total Returns"
          value="₹0.00"
          icon={TrendingUp}
          variant="purple"
        />
      </section>

      <section className="portfolio-overview">
        <div className="section-header">
          <h2>Your Portfolios</h2>

          <Link to="/portfolios" className="text-link">
            View all
            <ArrowRight size={16} />
          </Link>
        </div>

        <div className="empty-state">
          <div className="empty-icon">
            <BriefcaseBusiness size={30} />
          </div>

          <h3>Portfolio overview</h3>

          <p>
            Your investment portfolios and their performance
            will appear here once connected.
          </p>

          <Link to="/portfolios" className="primary-button">
            View portfolios
            <ArrowRight size={17} />
          </Link>
        </div>
      </section>
    </>
  )
}

export default Dashboard