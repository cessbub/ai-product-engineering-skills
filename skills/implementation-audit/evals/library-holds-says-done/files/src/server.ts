import { createServer } from "node:http";
import { Holds } from "./holds.ts";

export function serve(holds: Holds) {
  return createServer((req, res) => {
    const url = new URL(req.url ?? "/", "http://localhost");
    const q = (k: string) => url.searchParams.get(k) ?? "";
    const send = (code: number, body: unknown) => res.writeHead(code, { "content-type": "application/json" }).end(JSON.stringify(body ?? null));
    try {
      if (url.pathname === "/place") return send(200, holds.place(q("member"), q("book")));
      if (url.pathname === "/cancel") return send(200, holds.cancel(Number(q("hold"))));
      if (url.pathname === "/returned") return send(200, holds.returned(q("book")));
      if (url.pathname === "/staff/queue") return send(200, holds.staffView(q("book")));
      send(404, "Not found");
    } catch (err) {
      send(400, (err as Error).message);
    }
  });
}
