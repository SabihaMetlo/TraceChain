import express from "express";
import helmet from "helmet";
import cors from "cors";
import cookieParser from "cookie-parser";
import { env } from "./config/env";
import { router } from "./routes";

export const app = express();
app.use(helmet());
app.use(cors({ origin: env.webUrl, credentials: true }));
app.use(express.json());
app.use(cookieParser());
app.use("/api", router);
