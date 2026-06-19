function SourceCard({ url }) {
  return (
    <a
      href={url}
      target="_blank"
      rel="noreferrer"
      className="source-card"
    >
      {url}
    </a>
  );
}

export default SourceCard;