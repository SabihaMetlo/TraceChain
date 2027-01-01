import request from "supertest";
import { expect, it } from "vitest";
import { app } from "../src/app";

it("health check works", async () => {
  const res = await request(app).get("/api/health");
  expect(res.status).toBe(200);
});
