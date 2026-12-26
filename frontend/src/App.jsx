function App() {
  return (
    <div className="app-container">

      <aside className="sidebar">
        <h2 className="logo">FinSight</h2>

        <nav>
          <a href="/" className="active">Dashboard</a>
          <a href="/legacy/portfolio.html">Portfolios</a>
          <a href="/legacy/analytics.html">Analytics</a>
        </nav>
      </aside>

      <main className="main-content">

        <header className="topbar">
          <h1>Dashboard</h1>
          <p>Welcome to FinSight</p>
        </header>

        <section className="summary-cards">

          <div className="card">
            <h3>Total Portfolio Value</h3>
            <p>₹0.00</p>
          </div>

          <div className="card">
            <h3>Total Investment</h3>
            <p>₹0.00</p>
          </div>

          <div className="card">
            <h3>Total Returns</h3>
            <p>₹0.00</p>
          </div>

        </section>

        <section className="portfolio-overview">
          <h2>Your Portfolios</h2>
          <p>Your portfolio overview will appear here.</p>
        </section>

      </main>

    </div>
  )
}

export default App