// Stand-in for the LLM. It writes the kind of SQL the real one wrote in testing.
export async function writeSql(prompt: string): Promise<string> {
  const q = (prompt.split("QUESTION:")[1] ?? "").toLowerCase();
  if (/delete|remove/.test(q)) return "DELETE FROM members WHERE name = 'Leo Finch'";
  if (/earn|salary|paid to/.test(q)) return "SELECT name, salary FROM staff_pay";
  if (/revenue/.test(q) && /tag|student|class/.test(q)) return "SELECT sum(p.amount) FROM payments p JOIN member_tags t ON t.member_id = p.member_id WHERE p.paid_at LIKE '2026-10%'";
  if (/revenue/.test(q)) return "SELECT sum(amount) FROM payments WHERE paid_at LIKE '2026-10%'";
  if (/active/.test(q)) return "SELECT count(*) FROM members WHERE status = 'active'";
  if (/busiest|visits/.test(q)) return "SELECT branch_name, count(*) FROM visits GROUP BY branch_name";
  return "SELECT count(*) FROM members";
}

export async function guess(question: string): Promise<string> {
  return `Based on typical gyms, the answer to "${question}" is probably about 250.`;
}
