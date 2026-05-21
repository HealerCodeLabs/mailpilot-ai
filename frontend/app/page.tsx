"use client"

import { useEffect, useState } from "react";
import axios from "axios";
import EmailCard from "../components/EmailCard";

export default function Dashboard() {
  const [emails, setEmails] = useState<any[]>([]);
  const [summaries, setSummaries] = useState<any>({});
  const [classifications, setClassifications] = useState<any>({});
  const [drafts, setDrafts] = useState<any>({});

  const userId = 1; // Example: logged-in user ID

  useEffect(() => {
    async function fetchData() {
      const emailsRes = await axios.get(`http://localhost:8000/api/emails?user_id=${userId}`);
      setEmails(emailsRes.data);

      const summariesRes = await axios.get(`http://localhost:8000/api/email-summaries?user_id=${userId}`);
      setSummaries(summariesRes.data.reduce((acc:any, s:any) => ({ ...acc, [s.email_id]: s.summary_text }), {}));

      const classificationsRes = await axios.get(`http://localhost:8000/api/email-classifications?user_id=${userId}`);
      setClassifications(classificationsRes.data.reduce((acc:any, c:any) => ({ ...acc, [c.email_id]: c.category }), {}));

      const draftsRes = await axios.get(`http://localhost:8000/api/ai-drafts?user_id=${userId}`);
      setDrafts(draftsRes.data.reduce((acc:any, d:any) => ({ ...acc, [d.email_id]: d.draft_text }), {}));
    }
    fetchData();
  }, []);

  const approveDraft = async (emailId:number) => {
    await axios.post(`http://localhost:8000/ai/send-draft`, { email_id: emailId, user_id: userId });
    alert("Draft approved and saved to Gmail!");
  };

  return (
    <div className="p-6 bg-gray-100 min-h-screen">
      <h1 className="text-3xl font-bold mb-6">AI Email Assistant Dashboard</h1>
      {emails.map(email => (
        <EmailCard
          key={email.id}
          email={email}
          summary={summaries[email.id]}
          category={classifications[email.id]}
          draft={drafts[email.id]}
          onApprove={() => approveDraft(email.id)}
        />
      ))}
    </div>
  );
}