function SummaryCard({ title, value, icon: Icon, variant }) {
  return (
    <article className="card">
      <div className="card-header">
        <h3>{title}</h3>

        <div className={`card-icon ${variant}`}>
          <Icon size={21} strokeWidth={1.8} />
        </div>
      </div>

      <p className="card-value">{value}</p>
    </article>
  )
}

export default SummaryCard