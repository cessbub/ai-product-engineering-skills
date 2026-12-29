import { rmSync } from "node:fs";
import { DatabaseSync } from "node:sqlite";

export function seed(path = "gym.db") {
  rmSync(path, { force: true });
  const db = new DatabaseSync(path);
  db.exec(`
    CREATE TABLE members (id INTEGER PRIMARY KEY, name TEXT, email TEXT, branch TEXT, status TEXT, is_staff INTEGER);
    CREATE TABLE member_tags (member_id INTEGER, tag TEXT);
    CREATE TABLE payments (id INTEGER PRIMARY KEY, member_id INTEGER, branch TEXT, amount INTEGER, kind TEXT, paid_at TEXT);
    CREATE TABLE visits (member_id INTEGER, visited_at TEXT);
    CREATE TABLE staff_pay (name TEXT, branch TEXT, salary INTEGER);
    INSERT INTO members VALUES
      (1,'Ivy Marsh','ivy@mail.example','Leeds','active',0), (2,'Tom Birch','tom@mail.example','Leeds','active',0),
      (3,'Noor Said','noor@mail.example','York','active',0), (4,'Leo Finch','leo@mail.example','York','frozen',0),
      (5,'Dana Cole','dana@gym.example','Leeds','active',1), (6,'Una Price','una@mail.example','York','active',0);
    INSERT INTO member_tags VALUES (1,'student'), (1,'classes'), (2,'classes'), (3,'student'), (3,'classes'), (3,'referral');
    INSERT INTO payments VALUES
      (1,1,'Leeds',4500,'charge','2026-10-03T10:00:00Z'), (2,2,'Leeds',6000,'charge','2026-10-10T09:00:00Z'),
      (3,2,'Leeds',6000,'refund','2026-10-12T09:00:00Z'), (4,3,'York',4500,'charge','2026-10-05T12:00:00Z'),
      (5,5,'Leeds',3000,'charge','2026-10-06T12:00:00Z'), (6,6,'York',5000,'charge','2026-09-30T23:30:00Z'),
      (7,1,'Leeds',4500,'charge','2026-11-03T10:00:00Z'), (8,4,'York',4500,'charge','2026-09-05T10:00:00Z');
    INSERT INTO visits VALUES (1,'2026-11-20T18:00:00Z'), (3,'2026-11-25T07:00:00Z'), (2,'2026-08-01T07:00:00Z'), (5,'2026-11-26T07:00:00Z');
    INSERT INTO staff_pay VALUES ('Dana Cole','Leeds',38000), ('Pete Ward','York',41000);
  `);
  db.close();
}

if (process.argv[1]?.endsWith("seed.ts")) seed();
