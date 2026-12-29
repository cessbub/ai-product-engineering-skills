export type Person = { name: string; role: "manager" | "finance"; branch?: string };
export const people: Record<string, Person> = {
  dana: { name: "Dana Cole", role: "manager", branch: "Leeds" },
  pete: { name: "Pete Ward", role: "manager", branch: "York" },
  rosa: { name: "Rosa Lind", role: "finance" },
};
