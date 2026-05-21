type Email = {
    sender: string;
    subject: string;
    body: string;
}

type Props = {
  email: Email;
  summary: string;
  category: string;
  draft: string;
  onApprove: () => void;
};

export default function EmailCard({ email, summary, category, draft, onApprove }: Props) {
  return (
    <div className="border p-4 rounded shadow mb-4 bg-white">
      <p><strong>From:</strong> {email.sender}</p>
      <p><strong>Subject:</strong> {email.subject}</p>
      <p><strong>Body:</strong> {email.body}</p>
      <p><strong>Summary:</strong> {summary}</p>
      <p><strong>Category:</strong> {category}</p>
      <p><strong>Draft:</strong> {draft}</p>
      <button
        className="mt-2 bg-green-500 text-white px-4 py-2 rounded hover:bg-green-600"
        onClick={onApprove}
      >
        Approve & Send
      </button>
    </div>
  );
}